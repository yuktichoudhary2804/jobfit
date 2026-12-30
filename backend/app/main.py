import os
from typing import Annotated

from fastapi import FastAPI, Form, HTTPException, UploadFile
from sqlalchemy import select,func

from app.database import Base, DbSession, engine
from app.education import compare_education
from app.models import Analysis, AnalysisSkill
from app.parser import ResumeParseError, extract_text
from app.schemas import AnalysisDetail, AnalysisSummary, SkillGap, StatusUpdate
from app.scorer import NoSkillsFoundError, score_resume
from app.skills import compare_skills, find_skills
from app.scorer import score_resume, NoSkillsFoundError
from typing import Annotated
from fastapi import FastAPI, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="JobFit API")

# Comma-separated list of sites allowed to call this API.
ALLOWED_ORIGINS = [
    origin.strip().rstrip("/")
    for origin in (os.getenv("ALLOWED_ORIGINS") or "http://localhost:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"]
)

Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/parse")
def parse_resume(file: UploadFile):
    data = file.file.read()
    try:
        text = extract_text(data)
    except ResumeParseError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    if(len(text) > 5*1024*1024):
        raise HTTPException(status_code=413, detail="The extracted text is too long.")
    return {"filename":file.filename, "characters":len(text), "text": text}

@app.post("/match")
def match_skills(file: UploadFile, job_description: Annotated[str, Form()]):
    try:
        text = extract_text(file.file.read())
    except ResumeParseError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

    required = find_skills(job_description)
    if not required:
        raise HTTPException(status_code=422, detail="No known skills found in the job description.")

    result = compare_skills(text, job_description)
    return {"filename": file.filename, "characters": len(text), "result": result}

@app.post("/score")
def score(file: UploadFile, jd_text: Annotated[str, Form(min_length=1)]):
    resume_text = parse_resume(file)["text"]
    try:
        return score_resume(resume_text,jd_text)
    except NoSkillsFoundError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
        
@app.post("/analyses",response_model=AnalysisDetail, status_code=201)
def create_analysis(
    db: DbSession,
    file: UploadFile,
    title: Annotated[str, Form(min_length=1, max_length=200)],
    company: Annotated[str, Form(min_length=1, max_length=200)],
    jd_text: Annotated[str, Form(min_length=1)],
):
    resume_text = parse_resume(file)["text"]
    try:
        result = score_resume(resume_text, jd_text)
    except NoSkillsFoundError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    
    analysis = Analysis(title=title, company=company, score=result["score"])
    analysis.skills = [
        *(AnalysisSkill(name=name, matched=True) for name in result["matched_skills"]),
        *(AnalysisSkill(name=name, matched=False) for name in result["missing_skills"]),
    ]
    db.add(analysis)
    db.commit()
    analysis.education = compare_education(resume_text, jd_text)
    return analysis

@app.get("/analyses",response_model=list[AnalysisSummary])
def list_analyses(db: DbSession):
    return db.scalars(select(Analysis).order_by(Analysis.created_at.desc())).all()

@app.get("/analyses/{analysis_id}",response_model=AnalysisDetail)
def get_analysis(analysis_id: int, db: DbSession):
    analysis = db.get(Analysis, analysis_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found.")
    return analysis

@app.patch("/analyses/{analysis_id}",response_model=AnalysisDetail)
def update_status(analysis_id: int, body: StatusUpdate, db:DbSession):
    analysis = get_analysis(analysis_id, db)
    analysis.status = body.status
    db.commit()
    return analysis

@app.delete("/analyses/{analysis_id}",status_code=204)
def delete_analysis(analysis_id: int, db: DbSession):
    analysis = get_analysis(analysis_id, db)
    db.delete(analysis)
    db.commit()
    
@app.get("/skills/gaps", response_model=list[SkillGap])
def skill_gaps(db: DbSession, limit: int = 10):
    query = (
        select(AnalysisSkill.name.label("skill"), func.count().label("jobs"))
        .where(AnalysisSkill.matched.is_(False))
        .group_by(AnalysisSkill.name)
        .order_by(func.count().desc(), AnalysisSkill.name)
        .limit(limit)
    )
    return db.execute(query).all()
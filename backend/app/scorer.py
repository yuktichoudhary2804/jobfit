from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.skills import compare_skills, find_skills

SKILL_WEIGHT = 0.7
TEXT_WEIGHT = 0.3

class NoSkillsFoundError(Exception):
    """The job description does not contain any known skills."""
    
def text_similarity(resume_text: str, jd_text:str) -> bool:
    try:
        vectors = TfidfVectorizer(stop_words="english").fit_transform([resume_text, jd_text])
    except ValueError:
        return 0.0
    return float(cosine_similarity(vectors[0], vectors[1])[0][0])

def score_resume(resume_text: str, jd_text: str) -> dict:
    skills = compare_skills(resume_text, find_skills(jd_text))
    matched, missing = skills["matched"], skills["missing"]
    if not matched and not missing:
        raise NoSkillsFoundError("No known skills found in the job description.")
    
    skill_score = len(matched)/(len(matched)+len(missing))
    text_score = text_similarity(resume_text, jd_text)
    overall_score = SKILL_WEIGHT * skill_score + TEXT_WEIGHT * text_score
    
    return{
        "score": round(overall_score*100),
        "skill_score": round(skill_score*100),
        "text_score": round(text_score*100),
        "matched_skills": matched,
        "missing_skills": missing,
    }
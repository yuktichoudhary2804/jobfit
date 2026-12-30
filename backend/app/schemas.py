from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict

Status = Literal["saved", "applied", "interview", "offer", "rejected"]

class AnalysisSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    company: str
    score: int
    status: str
    created_at: datetime


class EducationMatch(BaseModel):
    required: list[str]
    found: list[str]
    fields: list[str]
    meets_requirement: bool | None


class AnalysisDetail(AnalysisSummary):
    matched_skills: list[str]
    missing_skills: list[str]
    # Only sent when an analysis is created; it is not stored in the database.
    education: EducationMatch | None = None
    
class StatusUpdate(BaseModel):
    status: Status
    
class SkillGap(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    skill: str
    jobs: int
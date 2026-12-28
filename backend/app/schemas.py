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


class AnalysisDetail(AnalysisSummary):
    matched_skills: list[str]
    missing_skills: list[str]
    
class StatusUpdate(BaseModel):
    status: Status
    
class SkillGap(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    skill: str
    jobs: int
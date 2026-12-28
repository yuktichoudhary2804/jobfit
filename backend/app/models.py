from datetime import datetime, timezone

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Analysis(Base):
    __tablename__ = "analyses"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    company: Mapped[str] = mapped_column(String(200))
    score: Mapped[int]
    status: Mapped[str] = mapped_column(String(20), default="saved")
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc))

    skills: Mapped[list["AnalysisSkill"]] = relationship(cascade="all, delete-orphan")
    
    @property
    def matched_skills(self) -> list[str]:
        return [skill.name for skill in self.skills if skill.matched]
    
    @property
    def missing_skills(self) -> list[str]:
        return [skill.name for skill in self.skills if not skill.matched]
    
class AnalysisSkill(Base):
    __tablename__ = "analysis_skills"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    analysis_id: Mapped[int] = mapped_column(ForeignKey("analyses.id"))
    name: Mapped[str] = mapped_column(String(100))
    matched: Mapped[bool]
from beanie import Document, PydanticObjectId
from datetime import datetime
from typing import Optional, List
from pydantic import Field


class Job(Document):
    """Job model for the job searching platform"""

    title: str
    company: str
    description: str
    location: str
    job_type: str = Field(default="full-time")  # full-time, part-time, contract, remote
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills_required: List[str] = Field(default_factory=list)
    experience_required: str = Field(default="entry")  # entry, mid, senior, lead
    application_url: Optional[str] = None
    is_active: bool = Field(default=True)
    posted_date: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "jobs"
        indexes = [
            "title",
            "company",
            "location",
            "job_type",
            "skills_required",
            "is_active"
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Senior Backend Developer",
                "company": "Tech Corp",
                "description": "We are looking for a senior backend developer...",
                "location": "Remote",
                "job_type": "full-time",
                "salary_min": 80000,
                "salary_max": 120000,
                "skills_required": ["Python", "FastAPI", "MongoDB"],
                "experience_required": "senior",
                "application_url": "https://company.com/apply"
            }
        }

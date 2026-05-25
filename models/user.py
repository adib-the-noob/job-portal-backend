from beanie import Document
from datetime import datetime
from typing import Optional, List
from pydantic import Field


class User(Document):
    """User model for the job searching platform"""

    email: str
    full_name: str
    hashed_password: str
    is_active: bool = Field(default=True)
    is_employer: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "users"
        indexes = [
            "email",
            "full_name",
            "is_employer",
            "skills"
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "full_name": "John Doe",
                "hashed_password": "hashed_password_here",
                "is_active": True,
                "is_employer": False,
                "skills": ["Python", "FastAPI"],
                "experience_level": "mid",
                "resume_url": "https://example.com/resume.pdf",
                "portfolio_url": "https://portfolio.example.com"
            }
        }

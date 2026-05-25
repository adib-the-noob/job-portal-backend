from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class JobBase(BaseModel):
    """Base job schema"""
    title: str
    company: str
    description: str
    location: str
    job_type: str = "full-time"
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills_required: List[str] = []
    experience_required: str = "entry"
    application_url: Optional[str] = None


class JobCreate(JobBase):
    """Schema for creating a job"""
    pass


class JobUpdate(BaseModel):
    """Schema for updating a job"""
    title: Optional[str] = None
    company: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    job_type: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills_required: Optional[List[str]] = None
    experience_required: Optional[str] = None
    application_url: Optional[str] = None
    is_active: Optional[bool] = None


class JobResponse(JobBase):
    """Schema for job response"""
    id: str
    is_active: bool
    posted_date: datetime

    class Config:
        from_attributes = True

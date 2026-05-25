from fastapi import APIRouter, HTTPException
from typing import List
from models.job import Job
from schemas.job import JobResponse

job_router = APIRouter(prefix="/jobs", tags=["jobs"])


@job_router.get("/", response_model=List[JobResponse])
async def get_jobs():
    """Get all jobs"""
    jobs = await Job.find_all().to_list()
    return jobs


@job_router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: str):
    """Get a specific job by ID"""
    job = await Job.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

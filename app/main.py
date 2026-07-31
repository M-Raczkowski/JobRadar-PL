from fastapi import FastAPI, Depends, HTTPException
from app.db.session import get_db
from app.models.job import Job
from app.schemas.job import JobResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from collections import Counter

app = FastAPI()
@app.get("/jobs", response_model=list[JobResponse])
async def get_jobs(
        city: str | None = None,
        technology: str | None = None,
        limit: int = 20,
        offset: int = 0,
        db: AsyncSession = Depends(get_db)):
    stmt = select(Job)
    if city:
        stmt = stmt.where(Job.location.ilike(f"%{city}%"))
    if technology:
        stmt = stmt.where(Job.skills.any(technology))
    stmt = stmt.limit(limit).offset(offset)
    result = await db.execute(stmt)
    jobs = result.scalars().all()
    return jobs

@app.get("/jobs/{id}", response_model=JobResponse)
async def get_job(id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(Job).where(Job.id == id)
    result = await db.execute(stmt)
    existing_job = result.scalar_one_or_none()
    if existing_job is None:
        raise HTTPException(status_code= 404, detail = "Job not found")
    else:
        return existing_job

@app.get("/stats/technologies")
async def get_technology_stats(db: AsyncSession = Depends(get_db)):
    stmt= select(Job)
    result = await db.execute(stmt)
    jobs = result.scalars().all()
    all_skills = []
    for job in jobs:
        all_skills.extend(job.skills)
    counted = Counter(all_skills)
    return dict(counted)
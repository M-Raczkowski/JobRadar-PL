from fastapi import FastAPI, Depends
from app.db.session import get_db
from app.models.job import Job
from app.schemas.job import JobResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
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

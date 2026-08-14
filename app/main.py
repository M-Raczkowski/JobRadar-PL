from fastapi import FastAPI, Depends, HTTPException, Path, Query
from fastapi.middleware.cors import CORSMiddleware
from app.db.session import get_db
from app.models.job import Job
from app.schemas.job import JobResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.job_query import JobQueryParams
from app.analytics.aggregations import jobs_to_dataframe, get_top_technologies, get_weekly_trends
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/jobs", response_model=list[JobResponse])
async def get_jobs(
        params: JobQueryParams = Depends(),
        db: AsyncSession = Depends(get_db)):

    stmt = select(Job)
    if params.city:
        stmt = stmt.where(Job.location.ilike(f"%{params.city}%"))
    if params.technology:
        stmt = stmt.where(Job.skills.any(params.technology))
    stmt = stmt.limit(params.limit).offset(params.offset).order_by(Job.published_at.desc())
    result = await db.execute(stmt)
    jobs = result.scalars().all()
    return jobs

@app.get("/jobs/{id}", response_model=JobResponse)
async def get_job(id: int = Path(ge=1), db: AsyncSession = Depends(get_db)):
    stmt = select(Job).where(Job.id == id)
    result = await db.execute(stmt)
    existing_job = result.scalar_one_or_none()
    if existing_job is None:
        raise HTTPException(status_code= 404, detail = "Job not found")
    else:
        return existing_job

@app.get("/stats/technologies")
async def get_technology_stats(limit: int = Query(default = 10, ge = 1, le = 50),
        db: AsyncSession = Depends(get_db)):
    stmt= select(Job)
    result = await db.execute(stmt)
    jobs = result.scalars().all()
    jobs_df = jobs_to_dataframe(jobs)
    return get_top_technologies(jobs_df, limit=limit)

@app.get("/stats/trends")
async def get_weekly_trends_stats(db: AsyncSession = Depends(get_db)):
    stmt = select(Job)
    result = await db.execute(stmt)
    jobs = result.scalars().all()
    jobs_df = jobs_to_dataframe(jobs)
    return { str(week): count for week, count in get_weekly_trends(jobs_df).items()}
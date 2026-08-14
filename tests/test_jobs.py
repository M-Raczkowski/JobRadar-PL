from app.models.job import Job
from datetime import datetime


async def test_get_jobs(client):
    response = await client.get("/jobs")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

async def test_get_job_not_found(client):
    response = await client.get("/jobs/90000")
    assert response.status_code == 404
    assert response.json()["detail"] == "Job not found"

async def test_get_job_found(client, db_session):
    new_job = Job(
        title = "job",
        company = "company",
        location = "location",
        url = "url.com",
        skills = ["skill1", "skill2"],
        published_at = datetime(2026, 8, 1)
    )
    db_session.add(new_job)
    await db_session.commit()
    response = await client.get(f"/jobs/{new_job.id}")
    assert response.status_code == 200
    assert response.json()["title"]=="job"

async def test_get_technology_stats(client,db_session):
    new_job = Job(
        title = "job1",
        company = "company1",
        location = "location1",
        url = "url1.com",
        skills = ["skill1", "skill2", "skill4"],
        published_at = datetime(2026, 8, 1)
    )
    db_session.add(new_job)
    await db_session.commit()

    new_job = Job(
        title = "job2",
        company = "company2",
        location = "location2",
        url = "url2.com",
        skills = ["skill1", "skill3", "skill4"],
        published_at = datetime(2026, 8, 2)
    )
    db_session.add(new_job)
    await db_session.commit()
    response = await client.get("/stats/technologies")
    assert response.status_code == 200
    assert response.json()["skill1"] == 2
    assert response.json()["skill2"] == 1
    assert response.json()["skill3"] == 1
    assert response.json()["skill4"] == 2



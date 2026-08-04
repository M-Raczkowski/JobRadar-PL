from app.models.job import Job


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
        skills = ["skill1", "skill2"]
    )
    db_session.add(new_job)
    await db_session.commit()
    response = await client.get(f"/jobs/{new_job.id}")
    assert response.status_code == 200
    assert response.json()["title"]=="job"


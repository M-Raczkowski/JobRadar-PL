async def test_get_jobs(client):
    response = await client.get("/jobs")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
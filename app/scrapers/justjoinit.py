import requests
import asyncio
from sqlalchemy import select
from app.db.session import AsyncSessionLocal
from app.models.job import Job
from datetime import datetime

BASE_URL = "https://justjoin.it/api/candidate-api/offers"

def fetch_offers(from_cursor: int = 0, items_count: int = 100):
    params = {
        "sortBy": "publishedAt",
        "orderBy": "descending",
        "from": from_cursor,
        "itemsCount": items_count,
    }
    headers = {
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0",
    }
    response = requests.get(BASE_URL, params=params, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception("Failed to fetch offers")

def map_offer_to_job(offer: dict):
    return {
        "title":offer["title"],
        "company": offer["companyName"],
        "location": offer["city"],
        "skills": [item["name"] for item in offer["requiredSkills"]],
        "url": f"https://justjoin.it/job-offer/{offer['slug']}",
        "published_at": datetime.fromisoformat(offer["publishedAt"])
    }

def filter_jobs_by_city(jobs : list[dict], city: str):
    city_lower = city.lower()
    return [job for job in jobs if job["location"].lower() == city_lower]

def fetch_all_offers(max_pages: int | None= None):
    all_offers = []
    cursor = 0
    pages_fetched = 0
    while True:
        response = fetch_offers(from_cursor=cursor)
        all_offers.extend(response["data"])
        pages_fetched += 1
        if max_pages and pages_fetched >= max_pages:
            break
        if response["meta"]["next"] is None:
            break
        else:
            cursor = response["meta"]["next"]["cursor"]
    return all_offers

async def save_jobs_to_db(offers: list[dict]):
    async with AsyncSessionLocal() as session:
        for offer in offers:
            mapped = map_offer_to_job(offer)
            stmt = select(Job).where(Job.url == mapped["url"])
            result = await session.execute(stmt)
            existing_job = result.scalar_one_or_none()
            if existing_job is None:
                new_job = Job(**mapped)
                session.add(new_job)
        await session.commit()


if __name__ == "__main__":
    offers = fetch_all_offers(max_pages=2)
    print(f"Pobrano {len(offers)} ofert")
    asyncio.run(save_jobs_to_db(offers))
    print("Zapisano do bazy")
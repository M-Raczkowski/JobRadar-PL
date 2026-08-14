from pydantic import BaseModel
from datetime import datetime

class JobResponse(BaseModel):
    id: int
    title: str
    company : str
    location : str
    skills: list[str]
    url : str
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
    published_at : datetime
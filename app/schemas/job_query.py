from pydantic import BaseModel, Field

class JobQueryParams(BaseModel):
    city: str | None = None
    technology: str | None = None
    limit: int = Field(default=20, ge=1, le=100)
    offset: int = Field(default=0, ge=0)
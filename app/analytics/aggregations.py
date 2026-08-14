import pandas as pd
from app.models.job import Job


def jobs_to_dataframe(jobs: list[Job]) -> pd.DataFrame:
    data = [{"skills":job.skills, "published_at": job.published_at} for job in jobs ]
    return pd.DataFrame(data)

def get_top_technologies(df: pd.DataFrame, limit: int = 10) -> dict:
    exploded = df.explode("skills")
    return exploded["skills"].value_counts().head(limit).to_dict()

def get_weekly_trends(df: pd.DataFrame) -> dict:
    df["week"] = df["published_at"].dt.to_period("W")
    return df.groupby("week").size().to_dict()

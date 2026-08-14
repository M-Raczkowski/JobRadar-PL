from app.models.job import Job
from app.analytics.aggregations import jobs_to_dataframe, get_top_technologies, get_weekly_trends
import pandas as pd
from datetime import datetime

def test_jobs_to_dataframe():
    jobs = [
        Job(title="job1", company="c1", location="l1", url="u1.com", skills=["Python", "SQL"]),
        Job(title="job2", company="c2", location="l2", url="u2.com", skills=["Python", "Pandas"]),
    ]
    df = jobs_to_dataframe(jobs)
    assert df.shape[0] == 2
    assert list(df.columns) == ["skills", "published_at"]

def test_get_top_technologies():
    df = pd.DataFrame({
        "skills": [["Python", "SQL"], ["Python", "Docker"]]
    })
    assert get_top_technologies(df) == {"Python": 2,
                                        "SQL": 1,
                                        "Docker" : 1}

def test_get_weekly_trends():
    df = pd.DataFrame({
        "published_at": [datetime(2026,8,3), datetime(2026,8,4), datetime(2028,8,10)]
    })
    result = get_weekly_trends(df)
    assert result[pd.Period("2026-08-03", freq="W")] == 2
    assert result[pd.Period("2028-08-10", freq="W")]== 1
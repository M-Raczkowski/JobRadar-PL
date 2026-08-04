from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.db.session import get_db

@pytest.fixture
def test_engine():
    DATABASE_URL = "postgresql+asyncpg://jobradar:jobradar123@localhost:5433/jobradar_test"
    engine = create_async_engine(DATABASE_URL, echo=True)
    return engine

@pytest.fixture
async def db_session(test_engine):
    async with test_engine.connect() as connection:
        async with connection.begin():
            AsyncSessionLocal = async_sessionmaker(
                bind=connection,
                expire_on_commit = False,
                join_transaction_mode="create_savepoint"
            )
            async with AsyncSessionLocal() as session:
                yield session
            await connection.rollback()

@pytest.fixture
async def client(db_session):
    async def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    async with AsyncClient(transport=ASGITransport(app=app),
        base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()
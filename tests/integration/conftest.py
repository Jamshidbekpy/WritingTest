import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool 

from app.main import app
from app.database import Base
from app.dependencies import get_db


# Test uchun sqlite memory DB ishlatamiz
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

# 🔥 StaticPool ishlatamiz
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)  # har test uchun schema yaratadi
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)  # test tugaganda o‘chiradi


@pytest.fixture(scope="function")
def client(db_session):
    # dependency override
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)

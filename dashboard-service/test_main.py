import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_dashboard.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_get_dashboard_seeds_data():
    response = client.get("/data", headers={"Authorization": "Bearer mock_token"})
    assert response.status_code == 200
    assert "user_id" in response.json()
    assert "config" in response.json()

def test_update_config():
    response = client.put(
        "/config", 
        json={"config": {"charts": False, "theme": "light"}},
        headers={"Authorization": "Bearer mock_token"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "updated"

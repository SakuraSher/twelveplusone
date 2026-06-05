import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_auth.db"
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

def test_ssh_login_logging():
    response = client.post("/login/ssh", json={"ssh_fingerprint": "SHA256:mock", "ip_address": "192.168.1.1"})
    assert response.status_code == 200
    assert response.json()["status"] == "success"

def test_verify_user_unauthorized():
    response = client.get("/verify", headers={"Authorization": "Invalid Token"})
    assert response.status_code == 401

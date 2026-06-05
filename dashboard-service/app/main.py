import logging
import json
from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.orm import Session

from .config import settings
from .database import get_db, engine, Base
from .models import UserDashboardData
from .schemas import HealthResponse, DashboardConfigUpdate

Base.metadata.create_all(bind=engine)

logging.basicConfig(
    level=settings.log_level,
    format='{"time": "%(asctime)s", "level": "%(levelname)s", "service": "dashboard", "message": "%(message)s"}'
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Dashboard Service", version="1.0.0")

def get_current_user(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")
    # In a real microservice mesh, the API Gateway would validate the JWT 
    # and pass the user ID via a trusted header (e.g., X-User-Id).
    # For this scaffold, we extract a mock or rely on the token payload.
    return "user_123" 

@app.get("/health", response_model=HealthResponse)
def health_check():
    return {"status": "healthy", "service": "dashboard-service"}

@app.get("/data")
def get_dashboard(user_id: str = Depends(get_current_user), db: Session = Depends(get_db)):
    data = db.query(UserDashboardData).filter(UserDashboardData.user_id == user_id).first()
    if not data:
        data = UserDashboardData(user_id=user_id, widget_config='{"charts": true, "theme": "dark"}')
        db.add(data)
        db.commit()
        db.refresh(data)
    
    logger.info(f"Dashboard data fetched for user: {user_id}")
    return {"user_id": data.user_id, "config": json.loads(data.widget_config)}

@app.put("/config")
def update_config(update: DashboardConfigUpdate, user_id: str = Depends(get_current_user), db: Session = Depends(get_db)):
    data = db.query(UserDashboardData).filter(UserDashboardData.user_id == user_id).first()
    if data:
        data.widget_config = json.dumps(update.config)
    else:
        data = UserDashboardData(user_id=user_id, widget_config=json.dumps(update.config))
        db.add(data)
    db.commit()
    logger.info(f"Dashboard config updated for user: {user_id}")
    return {"status": "updated", "user_id": user_id}

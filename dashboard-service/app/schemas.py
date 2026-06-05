from pydantic import BaseModel
from typing import Optional, Dict, Any

class HealthResponse(BaseModel):
    status: str
    service: str

class DashboardConfigUpdate(BaseModel):
    config: Dict[str, Any]

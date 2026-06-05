from sqlalchemy import Column, Integer, String, Text
from .database import Base

class UserDashboardData(Base):
    __tablename__ = "dashboard_data"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, unique=True, index=True, nullable=False)
    widget_config = Column(Text)

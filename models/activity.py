from pydantic import BaseModel
from datetime import datetime

class Activity(BaseModel):
    goal_id: str 
    activity_type: str
    value: int
    timestamp: datetime

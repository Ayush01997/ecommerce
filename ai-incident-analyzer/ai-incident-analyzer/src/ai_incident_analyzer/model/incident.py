from datetime import datetime
from pydantic import BaseModel


class IncidentRequest(BaseModel):
    service: str
    error_code: str
    message: str
    correlation_id: str
    timestamp: datetime


class IncidentResponse(BaseModel):
    incident_id: str
    status: str

class IncidentDetailResponse(IncidentRequest):
    incident_id: str
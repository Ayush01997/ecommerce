from uuid import uuid4
from fastapi import FastAPI,Depends, status,HTTPException
from sqlalchemy.orm import Session
from ai_incident_analyzer.database import get_db
from ai_incident_analyzer.model.incident import (
    IncidentRequest,
    IncidentResponse,
)
from ai_incident_analyzer.model.incident_entity import IncidentEntity
from ai_incident_analyzer.model.incident import IncidentDetailResponse


app = FastAPI(
    title="AI Incident Analyzer",
    description="AI-powered incident investigation using RAG",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ai-incident-analyzer"
    }

@app.post(
    "/incidents",
    response_model=IncidentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_incident(incident: IncidentRequest, db: Session = Depends(get_db)):


    print("message from the spring: " , incident )

  # Step 1: Convert request DTO to database entity
    db_incident = IncidentEntity(
        service=incident.service,
        error_code=incident.error_code,
        message=incident.message,
        correlation_id=incident.correlation_id,
        timestamp=incident.timestamp
    )

        # Step 2: Save to PostgreSQL
    db.add(db_incident)
    db.commit()

        # Step 3: Refresh entity to get generated fields
    db.refresh(db_incident)

        # Step 4: Return API response
    return IncidentResponse(
        incident_id=db_incident.incident_id,
        status="STORED"
    )

@app.get(
    "/incidents/{incident_id}",
    response_model=IncidentDetailResponse
)
def get_incident(
    incident_id: str,
    db: Session = Depends(get_db)
):
    incident = db.get(IncidentEntity, incident_id)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return IncidentDetailResponse(
        incident_id=incident.incident_id,
        service=incident.service,
        error_code=incident.error_code,
        message=incident.message,
        correlation_id=incident.correlation_id,
        timestamp=incident.timestamp
    )




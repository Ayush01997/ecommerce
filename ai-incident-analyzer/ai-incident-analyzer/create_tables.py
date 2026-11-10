from ai_incident_analyzer.database import Base, engine
from ai_incident_analyzer.model.incident_entity import IncidentEntity
from ai_incident_analyzer.model.code_embedding_entity import CodeEmbeddingEntity

Base.metadata.create_all(bind=engine)

print("Database tables created successfully")
from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from pgvector.sqlalchemy import VECTOR

from ai_incident_analyzer.database import Base

class CodeEmbeddingEntity(Base):

    __tablename__ = "code_embeddings"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )

    file_path: Mapped[str] = mapped_column(String(500))

    class_name: Mapped[str | None] = mapped_column(String(200))

    method_name: Mapped[str | None] = mapped_column(String(200))    

    start_line: Mapped[int] = mapped_column(Integer)

    end_line: Mapped[int] = mapped_column(Integer)

    content: Mapped[str] = mapped_column(Text)

    embedding: Mapped[list[float]] = mapped_column(VECTOR(384))
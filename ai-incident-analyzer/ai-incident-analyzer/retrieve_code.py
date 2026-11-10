from sqlalchemy import select
from langchain_huggingface import HuggingFaceEmbeddings

from ai_incident_analyzer.database import SessionLocal
from ai_incident_analyzer.model.code_embedding_entity import CodeEmbeddingEntity


def retrieve_code(question: str):

    # Step 1: Load the same embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name = "all-MiniLM-L6-v2"
    )

    # convert the questions into the vectors
    query_vector = embeddings.embed_query(question)

    # Calculate cosine distance
    distance = CodeEmbeddingEntity.embedding.cosine_distance(
        query_vector
    )

    db = SessionLocal()

    try:
        query = (
            select(CodeEmbeddingEntity, distance.label("distance"))
            .order_by(distance)
            .limit(3)
        )

        results = db.execute(query).all()
        for chunk, score in results:
            print("\n---------------------")
            print("Class:", chunk.class_name)
            print("Method:", chunk.method_name)
            print("File:", chunk.file_path)
            print("Lines:", chunk.start_line, "-", chunk.end_line)
            print("Cosine distance:", round(score, 4))
            print("Code:\n", chunk.content)

    finally:
        db.close()

if __name__ == "__main__":
    retrieve_code("Where is the order not found exception thrown?")
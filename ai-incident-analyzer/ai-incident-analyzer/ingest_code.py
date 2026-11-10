from sqlalchemy import delete
from langchain_huggingface import HuggingFaceEmbeddings

from ai_incident_analyzer.database import SessionLocal
from ai_incident_analyzer.model.code_embedding_entity import CodeEmbeddingEntity
from ai_incident_analyzer.rag.code_loader import load_java_files
from ai_incident_analyzer.rag.java_chunker import chunk_java_code


SOURCE_PATH = "/Users/ayushverma/Documents/workspace-spring-tools-for-eclipse-5.1.1.RELEASE/ecommerce/order-service/src/main/java"


def ingest_code():

    # load file
    documents = load_java_files(SOURCE_PATH)

    # generate chunks 
    all_chunks = []

    for document in documents:
        chunks = chunk_java_code(document)
        all_chunks.extend(chunks)

    print("Total chunks:", len(all_chunks))

    if not all_chunks:
        raise ValueError("No Java chunks found")
    
    # create embedding 
    embeddings = HuggingFaceEmbeddings(
       model_name="all-MiniLM-L6-v2"
    )

    # extract content
    code_texts = []

    for chunk in all_chunks:
     code_texts.append(chunk["content"])

    # generate embeddings
    vectors = embeddings.embed_documents(code_texts)


    # Step 6: Save to PostgreSQL
    db = SessionLocal()

    try:
       
     # Replace existing code embeddings for this POC
     db.execute(delete(CodeEmbeddingEntity))

     for i, chunk in enumerate(all_chunks):
        code_entity = CodeEmbeddingEntity(
                file_path=chunk["file_path"],
                class_name=chunk["class_name"],
                method_name=chunk["method_name"],
                start_line=chunk["start_line"],
                end_line=chunk["end_line"],
                content=chunk["content"],
                embedding=vectors[i]
            )
        db.add(code_entity)

     db.commit()

     print("Embeddings stored successfully!")

    except Exception:
     db.rollback()
     raise

    finally:
     db.close()

if __name__ == "__main__":
    ingest_code()

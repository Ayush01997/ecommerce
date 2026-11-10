from ai_incident_analyzer.rag.code_loader import load_java_files
from ai_incident_analyzer.rag.java_chunker import chunk_java_code

SOURCE_PATH = "/Users/ayushverma/Documents/workspace-spring-tools-for-eclipse-5.1.1.RELEASE/ecommerce/order-service/src/main/java"

documents = load_java_files(SOURCE_PATH)

all_chunks = []

for document in documents:
    all_chunks.extend(chunk_java_code(document))

print(f"Total chunks: {len(all_chunks)}")

for chunk in all_chunks:
    if chunk["method_name"] == "getOrder" and chunk["class_name"] == "OrderService":
        print(chunk["content"])
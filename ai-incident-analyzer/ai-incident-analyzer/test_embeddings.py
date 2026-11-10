from langchain_huggingface import HuggingFaceEmbeddings

from ai_incident_analyzer.rag.code_loader import load_java_files
from ai_incident_analyzer.rag.java_chunker import chunk_java_code

SOURCE_PATH = "/Users/ayushverma/Documents/workspace-spring-tools-for-eclipse-5.1.1.RELEASE/ecommerce/order-service/src/main/java"

# load files
documents = load_java_files(SOURCE_PATH)

# generate the chunks
all_chunks = []


for document in documents:
    chunks = chunk_java_code(document)
    all_chunks.extend(chunks)

print("Total chunks:", len(all_chunks))

# Initializing the embedding models
embeddings = HuggingFaceEmbeddings(
    model_name = "all-MiniLM-L6-v2"
)

# extract the content
code_text = []

for chunk in all_chunks:
    code_text.append(chunk["content"])

# generate embeddings
vectors = embeddings.embed_documents(code_text)

print("Total vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))
print("First 5 values:", vectors[0][:5])
from pathlib import Path

def load_java_files(source_path: str) -> list[dict]:
    source_dir = Path(source_path)

    if not source_dir.is_dir():
        raise ValueError(f"Invalid source directory: {source_path}")
    
    documents = []

    for java_file in sorted(source_dir.rglob("*.java")):

        content = java_file.read_text(encoding="utf-8")

        document = {
            "file_name": java_file.name,
            "file_path": str(java_file.relative_to(source_dir)),
            "content": content
        }

        documents.append(document)

    return documents
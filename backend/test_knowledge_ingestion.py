from pathlib import Path

from app.services.knowledge_ingestion import ingest_document

PROJECT_ROOT = Path(__file__).resolve().parent.parent
knowledge_base = PROJECT_ROOT / "knowledge_base"

file_path = knowledge_base / "api_documentation.md"

inserted_count = ingest_document(str(file_path))

print("Document:", file_path.name)
print("Chunks inserted into Pinecone:", inserted_count)
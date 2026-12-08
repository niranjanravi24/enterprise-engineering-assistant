from pathlib import Path

from app.services.knowledge_ingestion import ingest_document

PROJECT_ROOT = Path(__file__).resolve().parent.parent
knowledge_base = PROJECT_ROOT / "knowledge_base"

total_inserted = 0

for file_path in knowledge_base.glob("*.md"):

    print(f"\nProcessing: {file_path.name}")

    inserted_count = ingest_document(str(file_path))

    print(f"Inserted chunks: {inserted_count}")

    total_inserted += inserted_count

print("\nKnowledge base ingestion completed!")
print("Total chunks inserted:", total_inserted)
from pathlib import Path

from app.services.document_processor import process_document

PROJECT_ROOT = Path(__file__).resolve().parent.parent
knowledge_base = PROJECT_ROOT / "knowledge_base"

for file_path in knowledge_base.glob("*.md"):

    chunks = process_document(str(file_path))

    print(f"\nDocument: {file_path.name}")
    print("Total chunks:", len(chunks))

    for i, chunk in enumerate(chunks, start=1):
        print(f"Chunk {i}: {len(chunk)} characters")

    print("-" * 50)
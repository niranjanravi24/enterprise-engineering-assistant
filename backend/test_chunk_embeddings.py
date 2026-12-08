from pathlib import Path

from app.services.document_processor import process_document
from app.services.gemini_service import generate_embedding

PROJECT_ROOT = Path(__file__).resolve().parent.parent
knowledge_base = PROJECT_ROOT / "knowledge_base"

# Test with the first Markdown document
file_path = knowledge_base / "api_documentation.md"

chunks = process_document(str(file_path))

print("Total chunks:", len(chunks))

# Generate embedding for the first chunk
embedding = generate_embedding(
    chunks[0],
    task_type="RETRIEVAL_DOCUMENT"
)

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
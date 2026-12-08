
from pathlib import Path

from app.services.document_processor import process_document
from app.services.gemini_service import generate_embedding
from app.services.pinecone_service import get_index


def ingest_document(file_path: str) -> int:
    """
    Process a document, generate embeddings,
    and store its chunks in Pinecone.
    """

    path = Path(file_path)
    chunks = process_document(str(path))

    index = get_index()
    documents = []

    for chunk_number, chunk in enumerate(chunks, start=1):

        embedding = generate_embedding(
            chunk,
            task_type="RETRIEVAL_DOCUMENT"
        )

        documents.append({
            "_id": f"{path.stem}-{chunk_number}",
            "title": path.name,
            "chunk_text": chunk,
            "Dense_vector": embedding
        })

    response = index.documents.upsert(
        namespace="engineering-knowledge",
        documents=documents
    )

    return response.upserted_count

from app.services.document_loader import load_document
from app.services.text_chunker import split_text


def process_document(file_path: str) -> list[str]:
    """
    Load a document and split its extracted text into chunks.
    """

    text = load_document(file_path)

    chunks = split_text(
        text,
        chunk_size=1000,
        overlap=200
    )

    return chunks
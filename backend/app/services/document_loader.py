
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def load_document(file_path: str) -> str:
    """
    Extract text from PDF, DOCX, Markdown and TXT files.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()

    # Extract text from TXT and Markdown
    if extension in [".txt", ".md"]:
        return path.read_text(encoding="utf-8")

    # Extract text from PDF
    elif extension == ".pdf":
        reader = PdfReader(str(path))

        pages = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages.append(text)

        return "\n".join(pages)

    # Extract text from DOCX
    elif extension == ".docx":
        document = Document(str(path))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs)

    else:
        raise ValueError(
            f"Unsupported document format: {extension}"
        )

from pathlib import Path

from app.services.document_loader import load_document

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Test all Markdown documents
knowledge_base = PROJECT_ROOT / "knowledge_base"

for file_path in knowledge_base.glob("*.md"):
    text = load_document(str(file_path))

    print(f"\nDocument: {file_path.name}")
    print("Extracted characters:", len(text))
    print("First 200 characters:")
    print(text[:200])
    print("-" * 50)

# Test PDF extraction
pdf_path = knowledge_base / "sample.pdf"

if pdf_path.exists():
    pdf_text = load_document(str(pdf_path))

    print("\nPDF Test")
    print("Extracted characters:", len(pdf_text))
    print("First 200 characters:")
    print(pdf_text[:200])
else:
    print("\nSample PDF not found.")


# Test DOCX extraction
docx_path = knowledge_base / "sampleDoc.docx"

if docx_path.exists():
    docx_text = load_document(str(docx_path))

    print("\nDOCX Test")
    print("Extracted characters:", len(docx_text))
    print("First 200 characters:")
    print(docx_text[:200])
else:
    print("\nSample DOCX not found.")
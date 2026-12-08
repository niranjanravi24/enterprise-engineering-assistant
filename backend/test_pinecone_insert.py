
from app.services.gemini_service import generate_embedding
from app.services.pinecone_service import get_index

# Sample document
title = "User Authentication"
chunk_text = (
    "The system should provide secure user authentication "
    "using email and password."
)

# Generate a 768-dimensional embedding
embedding = generate_embedding(
    chunk_text,
    task_type="RETRIEVAL_DOCUMENT"
)

# Connect to Pinecone
index = get_index()

# Insert the document and its embedding
response = index.documents.upsert(
    namespace="engineering-knowledge",
    documents=[
        {
            "_id": "test-auth-001",
            "title": title,
            "chunk_text": chunk_text,
            "Dense_vector": embedding
        }
    ]
)

print("Document insertion completed!")
print("Pinecone response:", response)

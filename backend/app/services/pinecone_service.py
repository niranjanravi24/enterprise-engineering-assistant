
from pinecone import Pinecone

from app.core.config import settings

# Initialize Pinecone client
pc = Pinecone(api_key=settings.PINECONE_API_KEY)

# Connect to our existing index
INDEX_NAME = "enterprise-knowledge"

index = pc.Index(INDEX_NAME)


def get_index():
    return index

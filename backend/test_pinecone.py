
from app.services.pinecone_service import get_index

index = get_index()

stats = index.describe_index_stats()

print("Pinecone connection successful!")
print("Index name: enterprise-knowledge")
print("Index statistics:", stats)

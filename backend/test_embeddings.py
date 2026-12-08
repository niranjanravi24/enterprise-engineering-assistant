
from google import genai
from google.genai import types

from app.core.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents="Enterprise software engineering assistant",
    config=types.EmbedContentConfig(
        output_dimensionality=768,
        task_type="RETRIEVAL_DOCUMENT"
    )
)

embedding = response.embeddings[0].values

print("Embedding generation successful!")
print("Vector dimensions:", len(embedding))
print("First 5 values:", embedding[:5])

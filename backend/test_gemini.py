
from google import genai
from google.genai import types

from app.core.config import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(
        headers={
            "x-goog-api-key": settings.GEMINI_API_KEY
        }
    )
)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an enterprise software engineering assistant does in two sentences."
)

print("Gemini API connection successful!")
print(response.text)

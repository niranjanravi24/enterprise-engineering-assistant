
import urllib.request
import urllib.error

from app.core.config import settings

url = "https://generativelanguage.googleapis.com/v1beta/models?pageSize=2"

request = urllib.request.Request(
    url,
    headers={
        "x-goog-api-key": settings.GEMINI_API_KEY
    }
)

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        print("HTTP Status:", response.status)
        print("Gemini authentication successful!")
        print(response.read().decode()[:1000])

except urllib.error.HTTPError as error:
    print("HTTP Status:", error.code)
    print("Authentication response:", error.read().decode())

except Exception as error:
    print("Connection error:", error)

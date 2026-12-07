
from fastapi import FastAPI

app = FastAPI(
    title="AI Engineering Assistant",
    description="AI-powered Enterprise Software Engineering Assistant",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "AI Engineering Assistant API is running!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

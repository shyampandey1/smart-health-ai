from fastapi import FastAPI
from app.api import inventory

app = FastAPI(
    title="Smart Health AI - District Admin API",
    description="Backend for real-time health centre management and AI redistribution.",
    version="1.0.0"
)

app.include_router(inventory.router)

@app.get("/health")
async def health_check():
    return {"status": "operational", "ai_engine": "connected", "database": "connected"}

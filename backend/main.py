
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="MediFlow AI API",
    description="Hospital operations and resource optimization platform",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def root():
    return {
        "project": "MediFlow AI",
        "version": "0.1.0",
        "status": "running",
        "description": "Hospital Resource and Operations Optimizer"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "service": "MediFlow AI Backend"
    }

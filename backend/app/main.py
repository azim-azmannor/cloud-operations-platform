from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import engine

app = FastAPI(
    title="Cloud Operations Platform API",
    description="Backend API for cloud operations and incident management.",
    version="0.1.0"

)

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:8000",

]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"], 
)


@app.get("/")
def root():
    return {
        "message": "Cloud Operations Platform API"

    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": "cloud-operations-api",
        "version": app.version

    }


@app.get("/api/v1/ready")
def readiness_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ready",
            "database": "connected"
        }

    except SQLAlchemyError:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "status": "not_ready",
                "database": "unavailable"
            }
        )
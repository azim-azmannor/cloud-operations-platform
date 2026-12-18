from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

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
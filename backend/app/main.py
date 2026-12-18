from fastapi import FastAPI

app = FastAPI(
    title="Cloud Operations Platform API",
    description="Backend API for cloud operations and incident management.",
    version="0.1.0"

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
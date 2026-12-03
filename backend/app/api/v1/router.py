from fastapi import APIRouter


v1_router = APIRouter()

# Created an endpoint that checks wether the backend is responding.
# health_check() runs when someone visits the /health endpoint.
@v1_router.get("/health")
def health_check(): 
    return {"status": "healthy"}




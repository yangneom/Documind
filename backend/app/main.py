from fastapi import FastAPI
from app.api.router import api_router # importing the router.py
from contextlib import asyccontextmanager # python tool that halps us manage something


# Name of we'll use to identify our API
app = FastAPI(title="DocuMind API")


# Include everything registred in this router in my application, and give those endpoints
# the /api/v1 prefix
app.include_router(api_router, prefix="/api/v1")

# First Endpoint GET 
@app.get("/")
def home():
    return {"message": "Welcome to Documind API!"}
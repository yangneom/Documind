from fastapi import APIRouter

from app.api.v1.router import v1_router


api_router = APIRouter()

# connection of the v1 router to the main router
api_router.include_router(v1_router)

# healthcheck
@api_router.get("/health")
def health_check():
    return {"status": "healthy"}



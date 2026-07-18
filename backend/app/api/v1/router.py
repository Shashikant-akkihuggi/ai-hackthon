from fastapi import APIRouter
from app.utils.response import success_response
from app.api.v1 import documents

api_router = APIRouter()

api_router.include_router(documents.router)

@api_router.get("/status")
def api_status():
    return success_response(
        message="API v1 operational",
        data={
            "version": "1.0.0",
            "endpoints": [
                "/api/v1/status",
                "/api/v1/documents/upload",
                "/api/v1/documents",
                "/api/v1/documents/{id}"
            ]
        }
    )

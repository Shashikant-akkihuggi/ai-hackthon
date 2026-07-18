from typing import Any, Optional
from pydantic import BaseModel

class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None
    error: Optional[str] = None

def success_response(message: str = "Success", data: Any = None) -> dict:
    return {
        "success": True,
        "message": message,
        "data": data,
        "error": None
    }

def error_response(message: str = "Error", error: str = None) -> dict:
    return {
        "success": False,
        "message": message,
        "data": None,
        "error": error
    }

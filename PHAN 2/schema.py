from pydantic import BaseModel, Field
from typing import Optional, Any
from fastapi import HTTPException

class PlayerCreate (BaseModel):
    player_code: str = Field(..., min_length=4, max_length=10)
    rating: float = Field(..., gt=0)
    team_id: int = Field(...)


class APIResponse (BaseModel):
    statusCode: int
    error: Optional[str]
    message: str
    data: Optional[Any]

def success_response (statusCode: int, message: str, data: Any):
    return APIResponse (
        statusCode= statusCode,
        error= None,
        message= message,
        data= data
    )

def fail_response (statusCode: int, message: str, error: str):
    raise HTTPException (
        status_code= statusCode,
        detail= {
            "statusCode": statusCode,
            "error": error,
            "message": message,
            "data": None
        }
    )
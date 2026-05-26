from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class ApiResponse(BaseModel):
    status: str
    data: dict[str, str]


@router.get("/health")
def health() -> ApiResponse:
    return {"status": "success", "data": {"state": "alive"}}


@router.get("/ready")
def ready() -> ApiResponse:
    return {"status": "success", "data": {"state": "ready"}}

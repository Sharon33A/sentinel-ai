from datetime import UTC, datetime

from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "sentinel-ai-api",
        "timestamp": datetime.now(UTC).isoformat(),
    }
from fastapi import APIRouter, status

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/", status_code=status.HTTP_200_OK)  # "/" e não "/health"
async def liveness_check():
    return {"status": "alive"}

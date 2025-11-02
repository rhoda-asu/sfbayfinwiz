from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])

@router.get("/live")
def live():
    return {"status": "ok"}

@router.get("/ready")
def ready():
    # In real apps, check DB connectivity, migrations, etc.
    return {"status": "ready"}

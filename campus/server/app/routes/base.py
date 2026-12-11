from fastapi import APIRouter

from app.routes.auth import router as auth_router
from app.routes.college import router as college_router

router = APIRouter(prefix="/api/v1")

router.include_router(auth_router)
router.include_router(college_router)
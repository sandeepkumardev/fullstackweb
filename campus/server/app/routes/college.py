from fastapi import APIRouter

from app.handlers.college import create_department, create_teacher

router = APIRouter(prefix="/college")

router.post("/department")(create_department)
router.post("/teacher")(create_teacher)
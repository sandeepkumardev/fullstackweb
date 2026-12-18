from fastapi import APIRouter

from app.handlers.department import create_department
from app.handlers.course import create_course
from app.handlers.teacher import create_teacher, list_teachers
from app.handlers.student import create_student

router = APIRouter(prefix="/college")

router.post("/department")(create_department)

router.post("/course")(create_course)

router.get("/teachers")(list_teachers)
router.post("/teacher")(create_teacher)

router.post("/student")(create_student)
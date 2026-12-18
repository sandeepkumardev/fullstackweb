from fastapi import APIRouter

from app.handlers.department import create_department, list_departments
from app.handlers.course import create_course, list_courses
from app.handlers.teacher import create_teacher, list_teachers
from app.handlers.student import create_student, list_students

router = APIRouter(prefix="/college")

router.get("/departments")(list_departments)
router.post("/department")(create_department)

router.get("/courses")(list_courses)
router.post("/course")(create_course)

router.get("/teachers")(list_teachers)
router.post("/teacher")(create_teacher)

router.get("/students")(list_students)
router.post("/student")(create_student)
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter


from structure.views import UniversityViewSet, FacultyViewSet, DepartmentViewSet
from teachers.views import TeacherViewSet
from students.views import StudentViewSet
from education.views import SubjectViewSet, CourseViewSet
from statement.views import GradeViewSet

router = DefaultRouter()

router.register('universities', UniversityViewSet)
router.register('faculties', FacultyViewSet)
router.register('departments', DepartmentViewSet)
router.register('teachers', TeacherViewSet)
router.register('students', StudentViewSet)
router.register('subjects', SubjectViewSet)
router.register('courses', CourseViewSet)
router.register('grades', GradeViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

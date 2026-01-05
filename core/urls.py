from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClassroomViewSet, StudentGroupViewSet, ScheduleViewSet

router = DefaultRouter()
router.register(r'classrooms', ClassroomViewSet)
router.register(r'groups', StudentGroupViewSet)
router.register(r'schedule', ScheduleViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
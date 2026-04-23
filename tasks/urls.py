from rest_framework.routers import DefaultRouter
from django.urls import include
from .views import TaskViewSet


router=DefaultRouter()

router.register(r'',TaskViewSet,basename="tasks")

urlpatterns=router.urls
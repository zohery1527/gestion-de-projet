from django.urls import include
from rest_framework.routers import DefaultRouter
from .views import CommentViewSet

router=DefaultRouter()

router.register(r'',CommentViewSet,basename="comments")

urlpatterns=router.urls
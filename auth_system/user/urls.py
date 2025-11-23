from django.urls import path
from rest_framework.routers import DefaultRouter
from user.views import AuthViewSet, ProfileViewSet, AdminViewSet

router = DefaultRouter()
router.register(r'auth', AuthViewSet, basename='auth')
router.register(r'profile', ProfileViewSet, basename='profile')
router.register(r'admin', AdminViewSet, basename='admin')
urlpatterns = router.urls

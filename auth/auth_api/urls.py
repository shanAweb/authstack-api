from django.urls import path
from . import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)
urlpatterns = [
    path("authentication/register", views.RegisterView.as_view()),
    path("authentication/login", TokenObtainPairView.as_view()),
    path("authentication/refresh", TokenRefreshView.as_view()),
    path("authentication/verify", TokenVerifyView.as_view())
]
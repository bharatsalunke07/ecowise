
from django.urls import path
from .views import RegisterView, ProfileView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # User registration
    path("register/", RegisterView.as_view(), name="register"),

    # User login - JWT token generation
    path("login/", TokenObtainPairView.as_view(), name="login"),


    # Refresh access token
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("profile/", ProfileView.as_view(), name="profile"),
]

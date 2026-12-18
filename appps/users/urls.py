
from django.urls import path

from .views import (
    RegisterView,
    MeView,
    UpdateUserView,
    UpdateProfileView,
    ChangePasswordView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("me/", MeView.as_view(), name="me"),
    path("update/", UpdateUserView.as_view(), name="update-user"),
    path("profile/", UpdateProfileView.as_view(), name="profile"),
    path("change-password/", ChangePasswordView.as_view(), name="change-password"),
]

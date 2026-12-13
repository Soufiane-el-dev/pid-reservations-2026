
from django.urls import path
from .views import UserSignUpView, profile, delete_account

app_name = "accounts"

urlpatterns = [
    path("signup/", UserSignUpView.as_view(), name="user-signup"),
    path("profile/", profile, name="profile"),
    path("profile/delete/", delete_account, name="delete-account"),
]

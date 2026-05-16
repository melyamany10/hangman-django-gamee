from django.urls import path

from .views import AccountLogoutView, EmailLoginView, SignupView


app_name = "accounts"

urlpatterns = [
    path("login/", EmailLoginView.as_view(), name="login"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("logout/", AccountLogoutView.as_view(), name="logout"),
]

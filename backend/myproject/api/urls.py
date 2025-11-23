from django.urls import path
from .views import RegisterView, LoginView,Apiview
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("list/", Apiview.as_view(), name="list"),
    
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]

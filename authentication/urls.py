from django.urls import path
from . import views

urlpatterns = [
    path('user-register/', views.UserRegisterView.as_view(), name='user-register'),
    path('login/', views.UserLoginView.as_view(), name='login'),
]
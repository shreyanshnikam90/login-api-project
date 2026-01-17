from django.urls import path
from .views import LoginAPIView, register_user, update_user

urlpatterns = [
    path('login/', LoginAPIView.as_view(), name='login'),
    path('register/', register_user, name='register'),
    path('update/<int:user_id>/', update_user, name='update-user'),
]

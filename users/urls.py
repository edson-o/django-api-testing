from django.urls import path
from .views import UserAPIView, UserFullAPIView

urlpatterns = [
    path('users/', UserAPIView.as_view()),
    path('users/full/', UserFullAPIView.as_view()),
    path('users/<int:pk>/', UserAPIView.as_view()),
]
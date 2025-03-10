from django.urls import path
from .views import UserProfileAPIView, UserProfileUpdateAPIView

urlpatterns = [
    path('user-profile/', UserProfileAPIView.as_view(), name='user-profile'),
    path('update-profile/', UserProfileUpdateAPIView.as_view(), name='edit-profile'),
]

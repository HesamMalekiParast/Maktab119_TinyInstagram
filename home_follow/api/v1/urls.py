from django.urls import path
from .views import UserProfileAPIView, UserProfileUpdateView

urlpatterns = [
    path('user-profile/', UserProfileAPIView.as_view(), name='user-profile'),
    path('update-profile/', UserProfileUpdateView.as_view(), name='edit-profile'),
]

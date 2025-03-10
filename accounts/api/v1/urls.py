from django.urls import path
from .views import RegisterAPIView, LoginAPIView, ListUsersAPIView, LogoutAPIView, VerifyOtpAPIView

urlpatterns = [
    path("register/", RegisterAPIView.as_view(), name="register"),
    path("login/", LoginAPIView.as_view(), name="login"),
    path('users/',ListUsersAPIView.as_view(), name='users_list'),
    path('logout/', LogoutAPIView.as_view(),name='logout'),

    path('verify-otp/', VerifyOtpAPIView.as_view(), name='verify_otp'),
]

from django.urls import path
from .views import RegisterAPIView, LoginAPIView, ListUsersAPIView, LogoutAPIView

urlpatterns = [
    path("register/", RegisterAPIView.as_view(), name="register"),
    path("login/", LoginAPIView.as_view(), name="login"),
    path('users/',ListUsersAPIView.as_view(), name='users_list'),
    path('logout/', LogoutAPIView.as_view(),name='logout'),
]

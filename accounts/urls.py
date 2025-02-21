from django.urls import path
from .views import login, register

urlpatterns = [
#     # path('register/', RegisterView.as_view(), name='register'),
#     # path('login/', LoginView.as_view(), name='login'),
#     # Other URL patterns...
        path('login/', login, name='login' ),
        path('register/', register, name='register' ),
]


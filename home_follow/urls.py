from django.urls import path
from .views import home_page, edit_profile

urlpatterns = [
    path('', home_page, name='home'),
    path('edit_profile/',edit_profile, name='edit_profile'),
]

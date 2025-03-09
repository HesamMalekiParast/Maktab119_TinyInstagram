from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from home_follow.utils import jwt_required

@jwt_required
def home_page(request):
    return render(request, 'home_page.html')

@jwt_required
def edit_profile(request):
    return render(request, 'edit_profile.html')

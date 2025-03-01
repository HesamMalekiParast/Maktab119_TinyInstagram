from django.contrib.auth.decorators import login_required
from django.shortcuts import render
@login_required(login_url='/login/')
def home_page(request):
    return render(request, 'home_page.html')

@login_required(login_url='/login/')
def edit_profile(request):
    return render(request, 'edit_profile.html')

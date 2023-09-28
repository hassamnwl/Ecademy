from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# Create your views here.

@login_required(login_url='/login/')
def dashboard(request):
    user = User.objects.all().first()
    full_name = user.first_name + user.last_name
    context = {
        "username":user.username,
        "full_name":full_name
    }
    return render(request, 'payments/dashboard.html' , {'user': context})

def index(request):
    return render(request , "payments/index.html")
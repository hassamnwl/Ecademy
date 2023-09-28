from django.urls import path
from . import views
# loginview
from django.contrib.auth import views as auth_views
from .forms import LoginForm

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path("",views.index , name="home"),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='payments/login.html',authentication_form=LoginForm), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page="login"), name='logout'),
]
from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
from .forms import LoginForm

app_name='main'

urlpatterns = [

    path('',views.index,name=" "),

    path('signup',views.signup,name="signup"),

    path('login/',auth_views.LoginView.as_view(template_name='login.html',authentication_form=LoginForm),name='login'),

    path('logout',views.logoutuser,name="logout"),

    path('contact',views.contact,name="contact"),

    path('terms',views.terms,name="terms"),
    
    path('privacy',views.privacy,name="privacy"),
    
    
]
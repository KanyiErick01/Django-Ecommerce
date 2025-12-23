from django.shortcuts import render,redirect
from Items.models import Category, Items
from .forms import SignUpForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import auth
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

def index(request):
    items=Items.objects.filter(is_sold=False)
    categories= Category.objects.all()

    return render(request,'Home.html',{
    'categories':categories, 
    'items':items
    })
def signup(request):
    if request.user.is_authenticated:
        return redirect('/')
    else:
        form=SignUpForm()

        if request.method=='POST':
            form=SignUpForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Acount was created successfully!')
                return redirect('login')

        context={'form':form}        
        return render(request,'Signup.html',context)

#def signup(request):
    #form=SignUpForm()
    #if request.method == "POST":
        form=SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
        
    context={'form':form}
    return render(request, 'Signup.html',context)

def logoutuser(request):
    logout(request, )

    return redirect('/login/')


def contact(request):
    return render(request, 'Contact.html')

def terms(request):
    return render(request, 'Terms.html')

def privacy(request):
    return render(request, 'Privacy.html')
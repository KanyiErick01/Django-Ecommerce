from django.shortcuts import render,redirect
from Items.models import Category, Items
from .forms import SignUpForm

def index(request):
    items=Items.objects.filter(is_sold=False)[0:6]
    categories= Category.objects.all()

    return render(request,'home.html',{
    'categories':categories, 
    'items':items
    })

def signup(request):
    if request.method == 'POST':
        form=SignUpForm(request.POST)
        
        if form.is_valid():
            form.save()

            return redirect('/login/')
    else:
        form=SignUpForm()

    return render(request, 'Signup.html',{'form':form})

def contact(request):
    return render(request, 'Contact.html')
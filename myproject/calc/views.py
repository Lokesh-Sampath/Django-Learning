from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.http import HttpResponse
from django.contrib import messages
from .models import Emp

def hello(request):
    return render(request,'home.html',{'name' : 'Loki'})

def add(request):
    
    val1 = int(request.GET["num1"])
    val2 = int(request.GET["num2"])
    res = val1+val2
    return render(request,'result.html',{"result" : res})

def emp_list(request):
    emps = Emp.objects.all()
    return render(request, "emp_list.html",{'emps':emps})

def registration(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.info(request,"Password do not match")
            return redirect('registration')


        if User.objects.filter(username=username).exists():
            messages.info(request,"Username already exist")
            return redirect('registration')

        else : 
            user = User.objects.create_user(
             username=username,
             email=email,
             password=password
             )
            user.save()
            return redirect('login')
        

        return HttpResponse("Successfully data added")

    return render(request, 'registration.html')

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = auth.authenticate(username=username, password=password)
        
        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.info(request, 'Invalid credentials')
            return redirect('login')

    # GET request
    return render(request, 'login.html')

def logout(request):
    logout(request)
    messages.info(request,"The user has been logged out")
    return redirect('login')
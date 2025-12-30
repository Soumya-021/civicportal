from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Complaint


def home(request):
    return render(request, 'complaints/home.html')


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'complaints/login.html', {'error': 'Invalid login'})
    return render(request, 'complaints/login.html')


def register_view(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST['username'],
            email=request.POST['email'],
            password=request.POST['password']
        )
        return redirect('login')
    return render(request, 'complaints/register.html')


@login_required
def add_complaint(request):
    if request.method == "POST":
        Complaint.objects.create(
            user=request.user,
            title=request.POST['title'],
            description=request.POST['description']
        )
        return redirect('my_complaints')
    return render(request, 'complaints/report.html')


@login_required
def my_complaints(request):
    complaints = Complaint.objects.filter(user=request.user)
    return render(request, 'complaints/my_complaints.html', {'complaints': complaints})


def logout_view(request):
    logout(request)
    return redirect('login')

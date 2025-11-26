from django.shortcuts import render

def home(request):
    return render(request,'bboard/home.html')

def login_page(request):
    return render(request,'bboard/login.html')

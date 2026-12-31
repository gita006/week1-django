from django.shortcuts import render

def login_view(request):
    return render(request, 'customers/login.html')

def register_view(request):
    return render(request, 'customers/register.html')
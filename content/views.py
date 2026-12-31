from django.shortcuts import render

def home(request):
    return render(request, 'content/home.html')

def services(request):
    return render(request, 'content/services.html')

def pricing(request):
    return render(request, 'content/pricing.html')

def about(request):
    return render(request, 'content/about.html')

def contact(request):
    return render(request, 'content/contact.html')
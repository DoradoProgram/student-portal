from django.shortcuts import render

def home(request):
    return render(request, 'portal/home.html')

def courses(request):
    return render(request, 'portal/courses.html')

def faculty(request):
    return render(request, 'portal/faculty.html')

def contact(request):
    return render(request, 'portal/contact.html')
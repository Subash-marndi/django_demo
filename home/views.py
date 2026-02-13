from django.shortcuts import render,HttpResponse
from home.models import employee

# Create your views here.

def home(request):
    employees = employee.objects.all()
    context = {
        'employees': employees ,

    }
    return render(request, 'index.html' , context)

# def index(request):
#     return HttpResponse("this is home page !!")

def about(request):
    return HttpResponse("this is about page !!")

def services(request):
    return HttpResponse("this is services of the  page !!")

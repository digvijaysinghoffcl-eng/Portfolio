from django.shortcuts import render, redirect
from .models import contect
from . import models

# Create your views here.

def index(request):

    res=""

    if request.method =="POST":

       name = request.POST.get('name')
       email = request.POST.get('email')
       job_role = request.POST.get('job_role')
       message = request.POST.get('message')

       if contect.objects.filter(email=email).exists():

           res="Email already exists"
       else:
           contect.objects.create(
               name=name,
               email=email,
               job_role=job_role,
               message=message
           )
           return redirect ('thanks')




    return render(request, 'index.html', {'res':res})

def thanks(request):
    return render (request,'thanks.html')

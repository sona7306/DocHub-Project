from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect


# Create your views here.


# base view
# ....................




def index(request):
    return render(request,'index.html')

def admin(request):
    return render(request,'admin/adminbase.html')

def doctor(request):
    return render(request,'doctor/doctorbase.html')

def patient(request):
    return render(request,'patient/patientbase.html')






def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
           login(request, user)
           if user.is_staff:
              return redirect('admin')
           elif user.is_doctor:
              return redirect('doctor')
           elif user.is_patient:
              return redirect('patient')

        else:
            messages.info(request,'Username or password is incorrect')
    return render(request,'login.html')


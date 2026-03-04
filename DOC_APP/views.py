from django.contrib import messages
from django.contrib.auth import login, authenticate

from django.shortcuts import render, redirect

from DOC_APP.forms import LoginRegister, DoctorRegister, PatientRegister
from DOC_APP.models import Doctor, Patient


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



def doctor_add(request):
    if request.method == "POST":
        doctor_form = DoctorRegister(request.POST, request.FILES)
        login_form = LoginRegister(request.POST)

        if doctor_form.is_valid() and login_form.is_valid():
            doctor = login_form.save(commit=False)
            doctor.is_doctor = True
            doctor.save()

            user = doctor_form.save(commit=False)
            user.doctor_details = doctor
            user.save()

    else:
            doctor_form = DoctorRegister()
            login_form = LoginRegister()

    return render(request, 'register.html', {'doctor_form': doctor_form, 'login_form': login_form})






def patient_add(request):
    if request.method == "POST":
        patient_form = PatientRegister(request.POST,request.FILES)
        login_form = LoginRegister(request.POST)

        if patient_form.is_valid() and login_form.is_valid():
            # save login
            pat = login_form.save(commit=False)
            pat.is_patient = True
            pat.save()

            # save patient with FK
            user1 = patient_form.save(commit=False)
            user1.patient_details = pat
            user1.save()
    else:
        patient_form = PatientRegister()
        login_form= LoginRegister()

    return render(request,'patient_reg.html',{'patient_form':patient_form,'login_form':login_form})





def doctor_profile(request):
    data = request.user
    # print(data.id)
    doctor_profile = Doctor.objects.get(doctor_details=data.id)
    # print(doctor_profile.email)
    return render(request,"doctor/doctor_profile.html",{"data":doctor_profile})


def patient_profile(request):
    data = request.user
    # print(data.id)
    patient_profile = Patient.objects.get(patient_details=data.id)
    # print(patient_profile.phone)
    return render(request,"patient/patient_profile.html",{"data":patient_profile})




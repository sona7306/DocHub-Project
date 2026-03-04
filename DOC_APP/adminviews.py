from django.contrib.auth import logout
from django.shortcuts import render, redirect

from DOC_APP.forms import DoctorRegister, PatientRegister
from DOC_APP.models import Doctor, Patient, Appointment, DoctorAvailability, AppointmentStatus, Booking


def doctor_list(request):
    data=Doctor.objects.all()
    print(data)
    return render(request,'admin/doctor_list.html',{'data':data})


def doctor_update(request,id):
    do_up=Doctor.objects.get(id=id)
    if request.method == "POST":
        up_form = DoctorRegister(request.POST,request.FILES,instance=do_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('doctor_list')
    else:
        doctor_form =DoctorRegister(instance=do_up)
    return render(request,'admin/doctor_update.html',{'data':doctor_form})



def doctor_delete(request,id):
    doctor_delete=Doctor.objects.get(id=id)
    doctor_delete .delete()
    return redirect('doctor_list')


def patient_list(request):
    data=Patient.objects.all()
    return render(request,'admin/patient_list.html',{'data':data})



def patient_update(request,id):
    pat_update=Patient.objects.get(id=id)
    if request.method == 'POST':
        patient_form =PatientRegister(request.POST,request.FILES,instance=pat_update)
        if patient_form.is_valid():
            patient_form.save()
            return redirect('doctor_list')
    else:
        patient_form =  PatientRegister(instance=pat_update)
    return render(request,'admin/patient_update.html',{'patient_form':patient_form})



def patient_delete(request,id):
    pat_delete=Patient.objects.get(id=id)
    pat_delete .delete()
    return redirect('patient_list')


def appointment_lists(request):
    data = Appointment.objects.all
    return render(request, 'admin/appointment_lists.html', {'data':data})



def availability_lists(request):
    data = DoctorAvailability.objects.all()
    return render(request, 'admin/availability_lists.html', {'data':data})


def status_list(request):
    data = AppointmentStatus.objects.all()
    return render(request, 'admin/status_list.html', {'data':data})


def booking_list(request):
    data=DoctorAvailability.objects.all()
    return render(request, "admin/booking_list.html", {"data":data})

def all_bookingss(request):
    bookings = Booking.objects.all()
    return render(request, "admin/all_bookingss.html", { "data": bookings})


def Log_out(request):
    logout(request)
    return redirect('index')

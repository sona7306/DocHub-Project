from pydoc import doc

from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import redirect, render

from DOC_APP.forms import DoctorRegister, AppointmentRegister, DoctorAvailabilityForm, AppointmentStatusForm
from DOC_APP.models import Doctor, Appointment, DoctorAvailability, AppointmentStatus, Booking


def doc_edit(request):

    user = request.user
    doctor =Doctor.objects.get(doctor_details=user)

    if request.method == 'POST':
        doctor_form = DoctorRegister(request.POST,request.FILES, instance=doctor)
        if doctor_form.is_valid():
          doctor_form.save()
          return redirect('doctor_profile')
    else:
        doctor_form = DoctorRegister(instance=doctor)
    return render(request, 'doctor/doc_edit.html', {"data":doctor_form})


def appointment_list(request):
    data = Appointment.objects.all
    return render(request, 'doctor/appointment_list.html', {'data':data})



def appointment_update(request,id):
    appointment_up=Appointment.objects.get(id=id)
    if request.method == 'POST':
        up_form = AppointmentRegister(request.POST,instance=appointment_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('appointment_list')
    else:
        up_form = AppointmentRegister(instance=appointment_up)
    return render(request,'doctor/appointment_update.html',{"data":up_form})




def delete_data(request,id):
    data = Appointment.objects.get(id = id)
    data.delete()
    return redirect("appointment_list")




def add_availability(request):
    if request.method == 'POST':
        avl_form = DoctorAvailabilityForm(request.POST)
        if avl_form.is_valid():
            available = avl_form.save(commit=False)
            doc = Doctor.objects.get(doctor_details=request.user)
            available.doctor = doc
            available.save()
            return redirect('availability_list')
    else:
        avl_form = DoctorAvailabilityForm()
    return render(request, "doctor/add_availability.html", {"data":avl_form})


def availability_list(request):
    data = DoctorAvailability.objects.all()
    return render(request, 'doctor/availability_list.html', {'data':data})



def availability_update(request,id):
    availability_up=DoctorAvailability.objects.get(id=id)
    if request.method == 'POST':
        up_form = DoctorAvailabilityForm(request.POST,instance=availability_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('availability_list')
    else:
        up_form = DoctorAvailabilityForm(instance=availability_up)
    return render(request,'doctor/availability_update.html',{"data":up_form})




def delete_availability(request,id):
    data = DoctorAvailability.objects.get(id = id)
    data.delete()
    return redirect("availability_list")


def status_add(request):
    if request.method == 'POST':
         sta_form = AppointmentStatusForm(request.POST)
         if sta_form.is_valid():
            status = sta_form.save(commit=False)
            doc = Doctor.objects.get(doctor_details=request.user)
            status.doctor = doc
            status.save()
         return redirect('status_views')
    else:
            sta_form = AppointmentStatusForm()
    return render(request, "doctor/status_add.html", {"data":sta_form})



def status_views(request):
    data = AppointmentStatus.objects.all()
    return render(request, 'doctor/status_views.html', {'data':data})


def status_update(request,id):
    status_up=AppointmentStatus.objects.get(id=id)
    if request.method == 'POST':
        up_form = AppointmentStatusForm(request.POST,instance=status_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('status_views')
    else:
        up_form = AppointmentStatusForm(instance=status_up)
    return render(request,'doctor/status_update.html',{"data":up_form})




def delete_status(request,id):
    data = AppointmentStatus.objects.get(id = id)
    data.delete()
    return redirect("status_views")


def all_bookings(request):
    bookings = Booking.objects.all()
    return render(request, "doctor/all_bookings.html", { "data": bookings})

# doctor/views.py


def booking_status(request, id):
    booking = Booking.objects.filter(id=id).first()  # Booking object or None return ചെയ്യും

    if not booking:
        return render(request, "doctor/booking_status.html")  # Optional simple page

    if request.method == "POST":
        booking.status = request.POST.get("status")
        booking.save()
        return redirect('all_bookings')

    return render(request, "doctor/booking_status.html", {"booking": booking})


def Log_out(request):
    logout(request)
    return redirect('index')
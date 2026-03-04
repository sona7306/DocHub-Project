from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import redirect, render, get_object_or_404

from DOC_APP.forms import PatientRegister, AppointmentRegister
from DOC_APP.models import Patient, Appointment, Doctor, DoctorAvailability, AppointmentStatus, Booking


def patient_lists(request):
    data=Patient.objects.filter(patient_details=request.user)
    return render(request,'patient/patient_lists.html',{'data':data})



def patient_edit(request):

    user = request.user
    patient =Patient.objects.get(patient_details=user)

    if request.method == 'POST':
        patient_form = PatientRegister(request.POST,request.FILES, instance=patient)
        if patient_form.is_valid():
          patient_form.save()
          return redirect('patient_profile')
    else:
        patient_form = PatientRegister(instance=patient)
    return render(request, 'patient/patient_edit.html', {"data": patient_form})

def appointment_add(request):
    if request.method == "POST":
        appointment_form = AppointmentRegister(request.POST, request.FILES)

        if appointment_form.is_valid():
            appointment = appointment_form.save(commit=False)

            try:
                patient = Patient.objects.get(patient_details=request.user)
            except Patient.DoesNotExist:
                return render(request, "patient/appointment_add.html", {
                    "appointment_form": appointment_form,
                    "error": "Patient profile not found"
                })

            appointment.appointment_details = patient
            appointment.save()

            return redirect("patient")

    else:
        appointment_form = AppointmentRegister()

    return render(request, "patient/appointment_add.html", {"appointment_form": appointment_form})


def appointment_view(request):
    data = Appointment.objects.all
    return render(request, 'patient/appointment_view.html', {'data':data})



def availability(request):
    data = DoctorAvailability.objects.all()
    return render(request, 'patient/availability.html', {'data':data})




def status_view(request):
    data=AppointmentStatus.objects.all()
    return render(request, "patient/status_view.html", {"data":data})


def Log_out(request):
    logout(request)
    return redirect('index')





def book_now(request, id):
    patient = Patient.objects.get(patient_details=request.user)

    doctorAvailability = DoctorAvailability.objects.get(id=id)

    Booking.objects.create(
        DoctorAvailability=doctorAvailability,
        patient=patient
    )

    return redirect("booking_view")


def booking_view(request):
    bookings = Booking.objects.filter(patient__patient_details=request.user)
    for i in bookings:
        print(i.status)
    return render(request, "patient/booking_view.html", { "data": bookings})
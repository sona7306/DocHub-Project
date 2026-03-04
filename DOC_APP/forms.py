from django import forms
from django.contrib.auth.forms import UserCreationForm

from DOC_APP.models import Doctor, Login, Patient, Appointment, DoctorAvailability, AppointmentStatus, Booking


class LoginRegister(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label="password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="confirm password", widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields = ('username', 'password1', 'password2')




class DoctorRegister(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ('name', 'specialization', 'phone', 'email', 'experience_year', 'qualification', 'start_time','end_time', 'document')


class PatientRegister(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ('name', 'age', 'gender', 'address', 'phone_number', 'specification')

class AppointmentRegister(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ('appointment_time', 'appointment_date','specification')


class DoctorAvailabilityForm(forms.ModelForm):
    class Meta:
        model = DoctorAvailability
        fields = ('date', 'time', 'is_booked')


class AppointmentStatusForm(forms.ModelForm):
    class Meta:
        model = AppointmentStatus
        fields = ('appointment_details','date', 'time', 'status')


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ('status',)



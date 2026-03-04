
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import Model


# Create your models here.



class Login(AbstractUser):
    is_doctor = models.BooleanField(default=False)
    is_patient = models.BooleanField(default=False)



class Doctor(models.Model):
    doctor_details = models.OneToOneField("Login", on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=120)
    specialization = models.CharField(max_length=120)
    phone = models.CharField(max_length=120)
    email = models.EmailField()
    experience_year = models.IntegerField()
    qualification = models.CharField(max_length=120)
    start_time = models.TimeField()
    end_time = models.TimeField()
    document = models.FileField(upload_to='documents/')

    def __str__(self):
        return self.name


class Patient(models.Model):
    patient_details = models.OneToOneField("Login", on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=120)
    age = models.IntegerField()
    gender = models.CharField(max_length=120)
    address = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=120)
    specific = (
        ("CARDIOLOGY", "cardiology"),
        ("NEUROLOGY", "neurology"),
        ("PEDIATRIC", "pediatric"),
        ("DERMATOLOGY", "dermatology"),
        ("ORTHOLOGY", "orthology"),
        ("GENERAL", "general"),
    )
    specification = models.CharField(max_length=100,
                                     choices=specific,
                                     default="CARDIOLOGY")


    def __str__(self):
        return self.name


class Appointment(models.Model):
    appointment_details = models.ForeignKey('Patient', on_delete=models.CASCADE)
    appointment_time = models.TimeField()
    appointment_date = models.DateField()
    specific = (
        ("CARDIOLOGY", "cardiology"),
        ("NEUROLOGY", "neurology"),
        ("PEDIATRIC", "pediatric"),
        ("DERMATOLOGY", "dermatology"),
        ("ORTHOLOGY", "orthology"),
        ("GENERAL", "general"),
    )
    specification = models.CharField(max_length=100,
                                     choices=specific,
                                     default="CARDIOLOGY")

class DoctorAvailability(models.Model):
    doctor = models.ForeignKey('Doctor', on_delete=models.CASCADE, related_name="appointments")
    date = models.DateField()
    time = models.TimeField()
    is_booked = models.BooleanField(default=True)


class AppointmentStatus(models.Model):
    appointment_details = models.ForeignKey('Patient', on_delete=models.CASCADE)

    STATUS_CHOICES = (
    ("ON GOING", "on going"),
    ("COMPLETED", "completed"),
    )
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ON GOING",
    )



    def __str__(self):
        return self.appointment_details


class Booking(models.Model):
    DoctorAvailability = models.ForeignKey('DoctorAvailability', on_delete=models.CASCADE)
    patient = models.ForeignKey('Patient', on_delete=models.CASCADE)
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('token not available', 'Token not available'),
    )

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')










from django.contrib import admin
from DOC_APP import models

# Register your models here.


admin.site.register(models.Login)
admin.site.register(models.Doctor)
admin.site.register(models.Patient)
admin.site.register(models.Appointment)
admin.site.register(models.Booking)

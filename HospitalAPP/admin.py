from django.contrib import admin
from .models import (
    Doctor,
    Patient,
    Appointment,
    Availability,
    MedicalRecord,
    Prescription,
    Billing
)

admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)
admin.site.register(Availability)
admin.site.register(MedicalRecord)
admin.site.register(Prescription)
admin.site.register(Billing)

# Register your models here.

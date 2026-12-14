from django.db import models
from django.contrib.auth.models import User


# 1. Doctor Model
class Doctor(models.Model):

    user = models.OneToOneField(
        User, on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    experience = models.IntegerField()
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# 2. Patient Model
class Patient(models.Model):

    user = models.OneToOneField(
        User, on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name


# 3. Appointment Model
class Appointment(models.Model):

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE
    )

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE
    )

    date = models.DateField()
    time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Approved', 'Approved'),
            ('Rejected', 'Rejected'),
            ('Completed', 'Completed'),
        ],
        default='Pending'
    )

    def __str__(self):
        return self.patient.name


# 4. Doctor Availability
class Availability(models.Model):

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE
    )

    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return self.doctor.name

    


# 5. Medical Records
class MedicalRecord(models.Model):

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE
    )

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE
    )

    diagnosis = models.TextField()
    treatment = models.TextField(blank=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.patient.name


# 6. Prescription
class Prescription(models.Model):

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE
    )

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE
    )

    medicine = models.CharField(max_length=200)
    dosage = models.CharField(max_length=100)
    instructions = models.TextField()

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.medicine


# 7. Billing
class Billing(models.Model):

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Paid', 'Paid'),
        ],
        default='Pending'
    )

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.patient.name

# Create your models here.

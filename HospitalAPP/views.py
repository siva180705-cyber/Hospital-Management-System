
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status, viewsets
from django.contrib.auth.models import User

from .models import (
    Doctor,
    Patient,
    Appointment,
    Availability,
    MedicalRecord,
    Prescription,
    Billing
)

from .serializer import (
    RegisterSerializer,
    Doctorserializer,
    Patientserializer,
    Appointmentserializer,
    Availabilityserializer,
    MedicalRecordserializer,
    Prescriptionserializer,
    Billingserializer
)


# Patient Registration
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Registration Successful"},
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# Doctor Management
class DoctorView(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().order_by('-id')
    serializer_class = Doctorserializer
    permission_classes = [IsAuthenticated]


# Patient Management
class PatientView(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = Patientserializer
    permission_classes = [IsAuthenticated]


# Appointment Management
class AppointmentView(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = Appointmentserializer
    permission_classes = [IsAuthenticated]


# Doctor Availability
class AvailabilityView(viewsets.ModelViewSet):
    queryset = Availability.objects.all()
    serializer_class = Availabilityserializer
    permission_classes = [IsAuthenticated]


# Medical Records
class MedicalRecordView(viewsets.ModelViewSet):
    queryset = MedicalRecord.objects.all()
    serializer_class = MedicalRecordserializer
    permission_classes = [IsAuthenticated]


# Prescription Management
class PrescriptionView(viewsets.ModelViewSet):
    queryset = Prescription.objects.all()
    serializer_class = Prescriptionserializer
    permission_classes = [IsAuthenticated]


# Billing Management
class BillingView(viewsets.ModelViewSet):
    queryset = Billing.objects.all()
    serializer_class = Billingserializer
    permission_classes = [IsAuthenticated]


# Hospital Dashboard

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):

    data = {
        'doctors': Doctor.objects.count(),
        'patients': Patient.objects.count(),
        'appointments': Appointment.objects.count(),
        'records': MedicalRecord.objects.count(),
        'prescriptions': Prescription.objects.count(),
        'bills': Billing.objects.count(),
        'paid_bills': Billing.objects.filter(payment_status='Paid').count(),
        'pending_bills': Billing.objects.filter(payment_status='Pending').count()
    }

    return Response(data)


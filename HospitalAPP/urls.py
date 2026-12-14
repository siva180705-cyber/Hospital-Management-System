from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

from .views import (
    register,
    dashboard,
    DoctorView,
    PatientView,
    AppointmentView,
    AvailabilityView,
    MedicalRecordView,
    PrescriptionView,
    BillingView
)

router = DefaultRouter()

router.register('doctors', DoctorView)
router.register('patients', PatientView)
router.register('appointments', AppointmentView)
router.register('availability', AvailabilityView)
router.register('medical-records', MedicalRecordView)
router.register('prescriptions', PrescriptionView)
router.register('billing', BillingView)


urlpatterns = [

    path('register/', register),

    path('login/', TokenObtainPairView.as_view()),

    path('token/refresh/', TokenRefreshView.as_view()),

    path('dashboard/', dashboard),

    path('', include(router.urls)),
]
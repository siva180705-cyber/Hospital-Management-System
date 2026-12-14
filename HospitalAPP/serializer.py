from rest_framework import serializers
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


# Patient Registration
class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    age = serializers.IntegerField(write_only=True)
    gender = serializers.CharField(write_only=True)
    phone = serializers.CharField(write_only=True)
    address = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'first_name',
            'age',
            'gender',
            'phone',
            'address'
        ]

    def create(self, validated_data):

        age = validated_data.pop('age')
        gender = validated_data.pop('gender')
        phone = validated_data.pop('phone')
        address = validated_data.pop('address')

        password = validated_data.pop('password')

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        Patient.objects.create(
            user=user,
            name=user.first_name,
            age=age,
            gender=gender,
            phone=phone,
            address=address
        )

        return user


# Doctor Serializer

class Doctorserializer(serializers.ModelSerializer):
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Doctor
        fields = [
            'id',
            'username',
            'password',
            'name',
            'specialization',
            'phone',
            'email',
            'experience',
            'available'
        ]

    def create(self, validated_data):
        username = validated_data.pop('username')
        password = validated_data.pop('password')

        user = User.objects.create_user(
            username=username,
            password=password,
            email=validated_data['email']
        )

        doctor = Doctor.objects.create(
            user=user,
            **validated_data
        )

        return doctor



# Patient Serializer
class Patientserializer(serializers.ModelSerializer):

    class Meta:
        model = Patient
        fields = '__all__'


# Appointment Serializer
class Appointmentserializer(serializers.ModelSerializer):

    class Meta:
        model = Appointment
        fields = '__all__'


# Availability Serializer
class Availabilityserializer(serializers.ModelSerializer):

    class Meta:
        model = Availability
        fields = '__all__'


# Medical Record Serializer
class MedicalRecordserializer(serializers.ModelSerializer):

    class Meta:
        model = MedicalRecord
        fields = '__all__'


# Prescription Serializer
class Prescriptionserializer(serializers.ModelSerializer):

    class Meta:
        model = Prescription
        fields = '__all__'


# Billing Serializer
class Billingserializer(serializers.ModelSerializer):

    class Meta:
        model = Billing
        fields = '__all__'
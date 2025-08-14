from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Appointment

class UserSerializer(serializers.ModelSerializer):
    role = serializers.CharField(source='profile.role', read_only=True)
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role']

class AppointmentSerializer(serializers.ModelSerializer):
    patient = UserSerializer(read_only=True)
    patient_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True, source='patient')
    doctor_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True, source='doctor')
    doctor = UserSerializer(read_only=True)

    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'patient_id', 'doctor', 'doctor_id', 'scheduled_time', 'reason', 'status', 'created_at', 'updated_at']
        read_only_fields = ['status', 'created_at', 'updated_at']

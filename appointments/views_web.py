from django.shortcuts import render
from .models import Appointment

def patient_dashboard(request):
    appts = Appointment.objects.filter(patient=request.user) if request.user.is_authenticated else []
    return render(request, 'appointments/patient_dashboard.html', {'appointments': appts})

def doctor_dashboard(request):
    appts = Appointment.objects.filter(doctor=request.user) if request.user.is_authenticated else []
    return render(request, 'appointments/doctor_dashboard.html', {'appointments': appts})

def staff_dashboard(request):
    appts = Appointment.objects.all() if request.user.is_authenticated and request.user.is_staff else []
    return render(request, 'appointments/staff_dashboard.html', {'appointments': appts})

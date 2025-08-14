from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from .models import Appointment
from .serializers import AppointmentSerializer, UserSerializer
from .permissions import IsOwnerOrStaff
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView
from rest_framework.authtoken.views import ObtainAuthToken
from django.shortcuts import render

def patient_dashboard(request):
    return render(request, 'appointments/patient_dashboard.html')

def doctor_dashboard(request):
    return render(request, 'appointments/doctor_dashboard.html')

def staff_dashboard(request):
    return render(request, 'appointments/staff_dashboard.html')

class RegisterPatientView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        email = request.data.get('email')
        if not username or not password:
            return Response({'error': 'username and password required'}, status=400)
        if User.objects.filter(username=username).exists():
            return Response({'error': 'username exists'}, status=400)
        user = User.objects.create_user(username=username, password=password, email=email)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key}, status=201)

class CustomObtainAuthToken(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        resp = super().post(request, *args, **kwargs)
        token = Token.objects.get(key=resp.data['token'])
        user = token.user
        serializer = UserSerializer(user)
        return Response({'token': token.key, 'user': serializer.data})

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrStaff]

    def get_queryset(self):
        user = self.request.user
        qs = super().get_queryset()
        if user.is_staff:
            return qs
        if hasattr(user, 'profile') and user.profile.role == 'DOCTOR':
            return qs.filter(doctor=user)
        return qs.filter(patient=user)

    def perform_create(self, serializer):
        if hasattr(self.request.user, 'profile') and self.request.user.profile.role == 'PATIENT':
            serializer.save(patient=self.request.user)
        else:
            serializer.save()

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def approve(self, request, pk=None):
        appt = self.get_object()
        user = request.user
        if not user.is_staff:
            return Response({'detail': 'Only staff can approve.'}, status=403)
        appt.status = 'APPROVED'
        appt.save()
        return Response(self.get_serializer(appt).data)

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def reject(self, request, pk=None):
        appt = self.get_object()
        user = request.user
        if not user.is_staff:
            return Response({'detail': 'Only staff can reject.'}, status=403)
        appt.status = 'REJECTED'
        appt.save()
        return Response(self.get_serializer(appt).data)

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AppointmentViewSet, RegisterPatientView, CustomObtainAuthToken
from django.views.generic import TemplateView
from . import views as web_views

router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet, basename='appointment')

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/register/', RegisterPatientView.as_view(), name='register'),
    path('api/token/', CustomObtainAuthToken.as_view(), name='api_token_auth'),
    path('', web_views.patient_dashboard, name='home'),
    path('doctor/', web_views.doctor_dashboard, name='doctor_dashboard'),
    path('staff/', web_views.staff_dashboard, name='staff_dashboard'),
    path('appointments/book/', TemplateView.as_view(template_name='appointments/appointment_form.html')),
]

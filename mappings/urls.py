from django.urls import path, include
from rest_framework.routers import DefaultRouter
from mappings.views import PatientDoctorMappingViewSet

router = DefaultRouter()
router.register(r'mappings', PatientDoctorMappingViewSet, basename='mapping')

urlpatterns = [
    path('', include(router.urls)),
    path('mappings/by-patient/<int:patient_id>/', PatientDoctorMappingViewSet.as_view({'get': 'by_patient'}), name='mapping-by-patient'),
]

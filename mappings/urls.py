from django.urls import path
from .views import MappingListCreateView, MappingDetailView

urlpatterns = [
    # POST /api/mappings/   — assign doctor to patient
    # GET  /api/mappings/   — list all mappings
    path("", MappingListCreateView.as_view(), name="mapping-list-create"),

    # GET    /api/mappings/<patient_id>/  — get all doctors for a patient
    # DELETE /api/mappings/<id>/          — remove a mapping by mapping ID
    path("<int:pk>/", MappingDetailView.as_view(), name="mapping-detail"),
]

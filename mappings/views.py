from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingDetailSerializer


class MappingListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """GET /api/mappings/ — Retrieve all patient-doctor mappings."""
        mappings = PatientDoctorMapping.objects.all()
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        """POST /api/mappings/ — Assign a doctor to a patient."""
        serializer = PatientDoctorMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MappingDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        """GET /api/mappings/<patient_id>/ — Get all doctors assigned to a specific patient."""
        mappings = PatientDoctorMapping.objects.filter(patient_id=pk)
        if not mappings.exists():
            return Response(
                {"error": "No mappings found for this patient."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = PatientDoctorMappingDetailSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        """DELETE /api/mappings/<id>/ — Remove a doctor from a patient."""
        try:
            mapping = PatientDoctorMapping.objects.get(pk=pk)
        except PatientDoctorMapping.DoesNotExist:
            return Response(
                {"error": "Mapping not found."}, status=status.HTTP_404_NOT_FOUND
            )
        mapping.delete()
        return Response(
            {"message": "Mapping deleted successfully."},
            status=status.HTTP_204_NO_CONTENT,
        )

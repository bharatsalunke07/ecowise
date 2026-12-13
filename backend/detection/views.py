
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status

from .models import WasteImage
from .serializers import WasteImageSerializer
from .ai_service import predict_waste


class WasteImageUploadView(generics.CreateAPIView):

    serializer_class = WasteImageSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        uploaded_image = serializer.save(
            uploaded_by=request.user
        )

        image_path = uploaded_image.image.path

        prediction = predict_waste(image_path)

        # Save AI results in PostgreSQL
        uploaded_image.detected = prediction["detected"]
        uploaded_image.category = prediction["category"]
        uploaded_image.confidence = prediction["confidence"]
        uploaded_image.detections = prediction["detections"]

        uploaded_image.save(
            update_fields=[
                "detected",
                "category",
                "confidence",
                "detections"
            ]
        )

        response_data = {
            **self.get_serializer(uploaded_image).data,
            "prediction": prediction
        }

        headers = self.get_success_headers(response_data)

        return Response(
            response_data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )



class WasteImageHistoryView(generics.ListAPIView):
    serializer_class = WasteImageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WasteImage.objects.filter(
            uploaded_by=self.request.user
        ).order_by("-uploaded_at")



class WasteImageDeleteView(generics.DestroyAPIView):
    serializer_class = WasteImageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WasteImage.objects.filter(
            uploaded_by=self.request.user
        )

    def perform_destroy(self, instance):
        if instance.image:
            instance.image.delete(save=False)

        instance.delete()

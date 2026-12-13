
from rest_framework import serializers
from .models import WasteImage


class WasteImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = WasteImage
        fields = [
            "id",
            "image",
            "category",
            "confidence",
            "detected",
            "detections",
            "uploaded_at"
        ]
        read_only_fields = [
            "id",
            "category",
            "confidence",
            "detected",
            "detections",
            "uploaded_at"
        ]

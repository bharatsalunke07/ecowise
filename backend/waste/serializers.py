
from rest_framework import serializers
from .models import WasteCategory


class WasteCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = WasteCategory
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "examples",
            "disposal_guidance",
            "is_active",
            "created_at",
            "updated_at",
        ]

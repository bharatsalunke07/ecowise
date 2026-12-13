
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import WasteCategory
from .serializers import WasteCategorySerializer


class WasteCategoryListView(generics.ListAPIView):
    serializer_class = WasteCategorySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return WasteCategory.objects.filter(is_active=True)

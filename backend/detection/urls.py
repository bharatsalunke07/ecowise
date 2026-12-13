
from django.urls import path
from .views import WasteImageUploadView

urlpatterns = [
    path(
        "upload/",
        WasteImageUploadView.as_view(),
        name="waste-image-upload"
    ),
]
from django.urls import path
from .views import (
    WasteImageUploadView,
    WasteImageHistoryView,
    WasteImageDeleteView
)

urlpatterns = [
    path("upload/", WasteImageUploadView.as_view(), name="waste-image-upload"),
    path("history/", WasteImageHistoryView.as_view(), name="waste-image-history"),
    path(
    "history/<int:pk>/",
    WasteImageDeleteView.as_view(),
    name="waste-image-delete"
),
]


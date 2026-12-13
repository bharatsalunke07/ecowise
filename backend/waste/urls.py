
from django.urls import path
from .views import WasteCategoryListView

urlpatterns = [
    path(
        "categories/",
        WasteCategoryListView.as_view(),
        name="waste-category-list"
    ),
]

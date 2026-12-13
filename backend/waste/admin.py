from django.contrib import admin
from .models import WasteCategory


@admin.register(WasteCategory)
class WasteCategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "is_active",
        "created_at",
    )

    list_filter = ("is_active",)

    search_fields = ("name", "description", "examples")

    prepopulated_fields = {"slug": ("name",)}

    ordering = ("name",)

from django.db import models

# Create your models here.

from django.db import models


class WasteCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    slug = models.SlugField(max_length=100, unique=True)

    description = models.TextField()

    examples = models.TextField(blank=True)

    disposal_guidance = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Waste Category"
        verbose_name_plural = "Waste Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


from django.db import models
from django.contrib.auth.models import User


class WasteImage(models.Model):

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="waste_images"
    )

    image = models.ImageField(upload_to="waste_images/")

    # AI detection results
    category = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    confidence = models.FloatField(
        blank=True,
        null=True
    )

    detections = models.JSONField(
        default=list,
        blank=True
    )

    detected = models.BooleanField(default=False)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"Waste Image - {self.uploaded_by.username}"

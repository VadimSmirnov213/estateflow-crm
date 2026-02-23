"""
Доменная модель: Объект недвижимости (квартира/дом).
"""
from django.db import models

from apps.core.models import TimestampedModel


class PropertyType(models.TextChoices):
    APARTMENT = "apartment", "Квартира"
    HOUSE = "house", "Дом"


class Property(TimestampedModel):
    """Объект недвижимости."""

    title = models.CharField("название", max_length=255)
    property_type = models.CharField(
        "тип",
        max_length=32,
        choices=PropertyType.choices,
        default=PropertyType.APARTMENT,
    )
    address = models.CharField("адрес", max_length=512)
    price = models.DecimalField("цена", max_digits=14, decimal_places=2, null=True, blank=True)
    area_sqm = models.DecimalField("площадь, м²", max_digits=8, decimal_places=2, null=True, blank=True)
    notes = models.TextField("заметки", blank=True)
    is_active = models.BooleanField("в работе", default=True)

    class Meta:
        verbose_name = "объект"
        verbose_name_plural = "объекты"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.get_property_type_display()}: {self.title} ({self.address})"

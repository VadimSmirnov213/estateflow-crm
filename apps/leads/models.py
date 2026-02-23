"""
Доменная модель: Лид (кто оставил заявку).
"""
from django.db import models

from apps.core.models import TimestampedModel


class Lead(TimestampedModel):
    """Лид — заявка от потенциального клиента."""

    name = models.CharField("имя", max_length=255)
    phone = models.CharField("телефон", max_length=32)
    email = models.EmailField("email", blank=True)
    source = models.CharField("источник", max_length=128, blank=True)
    notes = models.TextField("заметки", blank=True)

    class Meta:
        verbose_name = "лид"
        verbose_name_plural = "лиды"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.phone})"

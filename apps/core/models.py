"""
Базовые абстрактные модели (Domain layer).
Переиспользуются в приложениях для единообразия полей и поведения.
"""
from django.db import models


class TimestampedModel(models.Model):
    """Модель с полями создания и обновления."""

    created_at = models.DateTimeField("создано", auto_now_add=True)
    updated_at = models.DateTimeField("обновлено", auto_now=True)

    class Meta:
        abstract = True

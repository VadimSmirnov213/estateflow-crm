"""
Доменная модель: привязка лида к объекту со статусом.
Статусы: просмотр, назначен, сделка.
"""
from django.db import models

from apps.core.models import TimestampedModel
from apps.leads.models import Lead
from apps.properties.models import Property


class DealStatus(models.TextChoices):
    VIEW = "view", "Просмотр"
    APPOINTMENT = "appointment", "Назначен"
    DEAL = "deal", "Сделка"


class Deal(TimestampedModel):
    """Связь лида с объектом недвижимости и статус взаимодействия."""

    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="deals", verbose_name="лид")
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name="deals",
        verbose_name="объект",
    )
    status = models.CharField(
        "статус",
        max_length=32,
        choices=DealStatus.choices,
        default=DealStatus.VIEW,
    )
    notes = models.TextField("заметки", blank=True)

    class Meta:
        verbose_name = "привязка лид–объект"
        verbose_name_plural = "привязки лид–объект"
        ordering = ["-updated_at"]
        unique_together = [["lead", "property"]]

    def __str__(self):
        return f"{self.lead} — {self.property} ({self.get_status_display()})"

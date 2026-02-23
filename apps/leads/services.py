"""
Слой бизнес-логики: операции с лидами.
Используется из views, чтобы не дублировать логику.
"""
from django.db import transaction

from apps.leads.models import Lead


def create_lead(*, name: str, phone: str, email: str = "", source: str = "", notes: str = "") -> Lead:
    """Создание лида с валидацией на уровне сервиса."""
    with transaction.atomic():
        return Lead.objects.create(
            name=name.strip(),
            phone=phone.strip(),
            email=(email or "").strip(),
            source=(source or "").strip(),
            notes=(notes or "").strip(),
        )


def update_lead(
    lead: Lead,
    *,
    name: str = None,
    phone: str = None,
    email: str = None,
    source: str = None,
    notes: str = None,
) -> Lead:
    """Обновление лида."""
    if name is not None:
        lead.name = name.strip()
    if phone is not None:
        lead.phone = phone.strip()
    if email is not None:
        lead.email = (email or "").strip()
    if source is not None:
        lead.source = (source or "").strip()
    if notes is not None:
        lead.notes = (notes or "").strip()
    lead.save(update_fields=["name", "phone", "email", "source", "notes", "updated_at"])
    return lead

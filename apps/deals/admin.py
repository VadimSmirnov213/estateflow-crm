from django.contrib import admin
from apps.deals.models import Deal


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ("lead", "property", "status", "created_at", "updated_at")
    list_filter = ("status",)
    search_fields = ("lead__name", "property__title")
    raw_id_fields = ("lead", "property")

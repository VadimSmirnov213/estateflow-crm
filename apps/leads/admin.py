from django.contrib import admin
from apps.leads.models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "source", "created_at")
    list_filter = ("created_at",)
    search_fields = ("name", "phone", "email")

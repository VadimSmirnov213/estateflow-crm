from django.contrib import admin
from apps.properties.models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "property_type", "address", "price", "is_active", "created_at")
    list_filter = ("property_type", "is_active")
    search_fields = ("title", "address")

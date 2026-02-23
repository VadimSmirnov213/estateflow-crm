"""
Root URL configuration.
Presentation layer: routes to app namespaces.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls", namespace="dashboard")),
    path("leads/", include("apps.leads.urls", namespace="leads")),
    path("properties/", include("apps.properties.urls", namespace="properties")),
    path("deals/", include("apps.deals.urls", namespace="deals")),
]

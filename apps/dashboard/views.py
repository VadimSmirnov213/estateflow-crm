"""
Дашборд: сводка по лидам и объектам в работе.
"""
from django.views.generic import TemplateView
from django.db.models import Count

from apps.leads.models import Lead
from apps.properties.models import Property
from apps.deals.models import Deal, DealStatus


class DashboardView(TemplateView):
    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["lead_count"] = Lead.objects.count()
        context["property_count"] = Property.objects.count()
        context["property_active_count"] = Property.objects.filter(is_active=True).count()
        context["deal_count"] = Deal.objects.count()
        # По статусам сделок
        context["deals_by_status"] = (
            Deal.objects.values("status")
            .annotate(count=Count("id"))
            .order_by("-count")
        )
        context["recent_leads"] = Lead.objects.all()[:10]
        context["recent_properties"] = Property.objects.filter(is_active=True)[:10]
        context["recent_deals"] = Deal.objects.select_related("lead", "property").all()[:10]
        return context

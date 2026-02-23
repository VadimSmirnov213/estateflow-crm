from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from apps.deals.models import Deal
from apps.deals.forms import DealForm


class DealListView(ListView):
    model = Deal
    context_object_name = "deals"
    template_name = "deals/deal_list.html"
    paginate_by = 20


class DealDetailView(DetailView):
    model = Deal
    context_object_name = "deal"
    template_name = "deals/deal_detail.html"


class DealCreateView(CreateView):
    model = Deal
    form_class = DealForm
    template_name = "deals/deal_form.html"
    success_url = reverse_lazy("deals:list")

    def get_initial(self):
        initial = super().get_initial()
        try:
            lead_id = self.request.GET.get("lead")
            if lead_id:
                initial["lead"] = int(lead_id)
        except (TypeError, ValueError):
            pass
        try:
            property_id = self.request.GET.get("property")
            if property_id:
                initial["property"] = int(property_id)
        except (TypeError, ValueError):
            pass
        return initial


class DealUpdateView(UpdateView):
    model = Deal
    form_class = DealForm
    template_name = "deals/deal_form.html"
    context_object_name = "deal"
    success_url = reverse_lazy("deals:list")


class DealDeleteView(DeleteView):
    model = Deal
    template_name = "deals/deal_confirm_delete.html"
    success_url = reverse_lazy("deals:list")
    context_object_name = "deal"

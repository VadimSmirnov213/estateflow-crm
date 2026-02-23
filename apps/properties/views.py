from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from apps.properties.models import Property
from apps.properties.forms import PropertyForm


class PropertyListView(ListView):
    model = Property
    context_object_name = "properties"
    template_name = "properties/property_list.html"
    paginate_by = 20


class PropertyDetailView(DetailView):
    model = Property
    context_object_name = "property_obj"
    template_name = "properties/property_detail.html"


class PropertyCreateView(CreateView):
    model = Property
    form_class = PropertyForm
    template_name = "properties/property_form.html"
    success_url = reverse_lazy("properties:list")


class PropertyUpdateView(UpdateView):
    model = Property
    form_class = PropertyForm
    template_name = "properties/property_form.html"
    context_object_name = "property_obj"
    success_url = reverse_lazy("properties:list")


class PropertyDeleteView(DeleteView):
    model = Property
    template_name = "properties/property_confirm_delete.html"
    success_url = reverse_lazy("properties:list")
    context_object_name = "property_obj"

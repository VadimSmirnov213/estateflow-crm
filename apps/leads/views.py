"""
Presentation layer: представления для лидов.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from apps.leads.models import Lead
from apps.leads.forms import LeadForm


class LeadListView(ListView):
    model = Lead
    context_object_name = "leads"
    template_name = "leads/lead_list.html"
    paginate_by = 20


class LeadDetailView(DetailView):
    model = Lead
    context_object_name = "lead"
    template_name = "leads/lead_detail.html"


class LeadCreateView(CreateView):
    model = Lead
    form_class = LeadForm
    template_name = "leads/lead_form.html"
    success_url = reverse_lazy("leads:list")


class LeadUpdateView(UpdateView):
    model = Lead
    form_class = LeadForm
    template_name = "leads/lead_form.html"
    context_object_name = "lead"
    success_url = reverse_lazy("leads:list")


class LeadDeleteView(DeleteView):
    model = Lead
    template_name = "leads/lead_confirm_delete.html"
    success_url = reverse_lazy("leads:list")
    context_object_name = "lead"

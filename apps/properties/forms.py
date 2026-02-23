from django import forms
from apps.properties.models import Property


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ("title", "property_type", "address", "price", "area_sqm", "notes", "is_active")
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "property_type": forms.Select(attrs={"class": "form-select"}),
            "address": forms.TextInput(attrs={"class": "form-control"}),
            "price": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "area_sqm": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

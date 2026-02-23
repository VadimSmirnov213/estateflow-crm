from django import forms
from apps.deals.models import Deal


class DealForm(forms.ModelForm):
    class Meta:
        model = Deal
        fields = ("lead", "property", "status", "notes")
        widgets = {
            "lead": forms.Select(attrs={"class": "form-select"}),
            "property": forms.Select(attrs={"class": "form-select"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
        }

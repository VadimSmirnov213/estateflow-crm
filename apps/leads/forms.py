"""
Формы (Presentation/Validation layer).
"""
from django import forms
from apps.leads.models import Lead


class LeadForm(forms.ModelForm):
    """Форма создания/редактирования лида."""

    class Meta:
        model = Lead
        fields = ("name", "phone", "email", "source", "notes")
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Имя"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "+7 ..."}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "email@example.com"}),
            "source": forms.TextInput(attrs={"class": "form-control", "placeholder": "Источник"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Заметки"}),
        }

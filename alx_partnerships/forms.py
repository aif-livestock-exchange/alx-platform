from django import forms
from .models import PartnershipApplication

class PartnershipForm(forms.ModelForm):
    contact_consent = forms.BooleanField(
        required=True,
        label="I agree to be contacted by ALX regarding this application."
    )

    class Meta:
        model = PartnershipApplication
        fields = [
            "business_name", "contact_name", "phone",
            "email", "state", "location", "livestock_type",
            "purpose", "notes", "contact_consent",
        ]
        widgets = {"notes": forms.Textarea(attrs={"rows": 4})}

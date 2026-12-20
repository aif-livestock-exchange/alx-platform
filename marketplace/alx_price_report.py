
from django import forms
from django.http import HttpResponse
from django.shortcuts import redirect
from django.template import engines
from .models import LivestockPriceReport as M

class ReportForm(forms.ModelForm):
    class Meta:
        model = M
        fields = [f for f in ["livestock", "state", "market", "grade", "price", "basis", "price_type", "source", "report_date"] if M._meta.get_field(f).editable]

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price <= 0:
            raise forms.ValidationError("Enter a positive price.")
        return price

def report_price(request):
    form = ReportForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        report = form.save(commit=False)
        report.status = "pending"
        report.save()
        return redirect(request.path + "?submitted=1")
    template = engines["django"].from_string('{% extends "marketplace/alx_base.html" %}\n{% block title %}ALX | Report Market Price{% endblock %}\n{% block content %}\n<main class="alx-page">\n<h1>Report Market Price</h1>\n\n    <a href="/">Home</a>\n    <h2>Submit Market Price</h2>\n    {% if submitted %}<p>Report received. Pending verification.</p>{% endif %}\n    <form method="post">\n    {% csrf_token %}\n    {{ form.as_p }}\n    <button type="submit">Submit Price Report</button>\n    </form>\n    \n</main>\n{% endblock %}')
    return HttpResponse(template.render({"form":form,"submitted":request.GET.get("submitted") == "1"},request))

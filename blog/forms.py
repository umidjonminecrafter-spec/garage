from django.forms import ModelForm
from .models import Email, Contact


class EmailForm(ModelForm):
    class Meta:
        model = Email
        fields = '__all__'


class ContactForm(ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'


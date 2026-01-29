from django import forms
from .models import Contact

# class ContactForm(forms):
#     name = forms.CharField(max_length=100)
#     phone = forms.CharField()
#     email = forms.EmailField()
#     message = forms.CharField()
    
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'contact-form__input name', 'placeholder': 'Имя*'}),
            'email': forms.EmailInput(attrs={'class': 'contact-form__input mail', 'placeholder': 'Email*'}),
            'phone': forms.TextInput(attrs={'class': 'contact-form__input phone', 'placeholder': 'Телефон*'}),
            'message': forms.Textarea(attrs={'class': 'contact-form__input message', 'placeholder': 'Расскажите о проекте*'}),
        }
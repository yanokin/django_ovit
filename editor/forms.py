from django import forms
from core.models import Article, Page
from django.forms import DateTimeInput

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['slug', 'tag', 'title', 'thumbnail', 'description', 'created_date','draft']
        widgets = {
            'slug': forms.TextInput(),
            'tag': forms.TextInput(),
            'title': forms.TextInput(),
            'thumbnail': forms.ClearableFileInput(),
            'description': forms.TextInput(attrs={'class': 'article'}),
            'created_date': DateTimeInput(format='%Y-%m-%d %H:%M:%S', attrs={'type': 'datetime-local'}),
            'draft': forms.CheckboxInput(),
        }
        
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['preview'] = forms.CharField(widget=forms.HiddenInput(), required=False)
            
class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = ['title', 'description', 'keywords']
        widgets = {
            'title': forms.TextInput(),
            'description': forms.Textarea(),
            'keywords': forms.TextInput(),
        }
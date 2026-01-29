from django.db import models
from django import forms
from django.forms import ModelForm
from django_quill.fields import QuillField
from  django.utils import timezone


# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
class Article(models.Model):
    id = models.AutoField(primary_key=True)
    slug = models.SlugField(unique=True, max_length=155)
    tag = models.CharField(max_length=25)
    title = models.TextField(max_length=255)
    thumbnail = models.ImageField(upload_to='media')
    description = QuillField()
    created_date = models.DateTimeField(default=timezone.now)
    draft = models.BooleanField(default="True")
    
class Page(models.Model):
    id = models.AutoField(primary_key=True)
    kind = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    title = models.CharField(max_length=80)
    description = models.TextField()
    keywords = models.TextField()
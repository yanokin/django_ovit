from django.shortcuts import get_object_or_404, render, redirect
from django.db.models import F
from django.urls import reverse
from django.views import generic
from django.http import Http404, HttpResponse, HttpResponseRedirect
from django.template import loader
from django.contrib.auth.decorators import login_required

from django.conf import settings
from .forms import ContactForm
from django.core.mail import send_mail

from .models import Article, Page

# Create your views here.

def menuBlog(context):
    if Article.objects.all().filter(draft=False).exists():
        context['articlesExist'] = True
    else:
        context['articlesExist'] = False

def IndexView(request):
    try:
        page = Page.objects.get(name=request.resolver_match.url_name)
    except:
        page = Page.objects.get(name='default')
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            message = f"Имя: {form.cleaned_data['name']}\n"
            message += f"Телефон: {form.cleaned_data['phone']}\n"
            message += f"Email: {form.cleaned_data['email']}\n"
            message += f"Сообщение: {form.cleaned_data['message']}\n"
            form.save()
            send_mail(
                subject="Запрос на обратную связь с сайта ОВИТ",
                message=message,
                from_email="nika210802@gmail.com",
                recipient_list=["cinusdraw@gmail.com"],
            )
        form = ContactForm()
        context = {'form': form, 'page': page,
                   'anchor': 'contact', 'success': True}
        menuBlog(context)
        return render(request, 'pages/main.html', context)
    else:
        context = {'form': form, 'page': page}
        menuBlog(context)
        return render(request, 'pages/main.html', context)


def SmartHome(request):
    try:
        page = Page.objects.get(name=request.resolver_match.url_name)
    except:
        page = Page.objects.get(name='default')
    context = {'page': page}
    menuBlog(context)
    return render(request, 'pages/smart-home.html', context)


def Services1C(request):
    try:
        page = Page.objects.get(name=request.resolver_match.url_name)
    except:
        page = Page.objects.get(name='default')
    context = {'page': page}
    menuBlog(context)
    return render(request, 'pages/services-1c.html', context)


def WebDevelopment(request):
    try:
        page = Page.objects.get(name=request.resolver_match.url_name)
    except:
        page = Page.objects.get(name='default')
    form = ContactForm()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            message = f"Имя: {form.cleaned_data['name']}\n"
            message += f"Телефон: {form.cleaned_data['phone']}\n"
            message += f"Email: {form.cleaned_data['email']}\n"
            message += f"Сообщение: {form.cleaned_data['message']}\n"
            form.save()
            send_mail(
                subject="Запрос на обратную связь с сайта ОВИТ",
                message=message,
                from_email="nika210802@gmail.com",
                recipient_list=["cinusdraw@gmail.com"],
            )
        form = ContactForm()
        context = {'form': form, 'page': page, 'anchor': 'contact', 'success': True}
        menuBlog(context)
        return render(request, 'pages/web-development.html', context)
    context = {'form': form, 'page': page}
    menuBlog(context)
    return render(request, 'pages/web-development.html', context)


def Articles(request):
    try:
        page = Page.objects.get(name=request.resolver_match.url_name)
    except:
        page = Page.objects.get(name='default')
    articles = Article.objects.all().filter(draft=False).values()
    context = {'articles': articles, 'page': page}
    menuBlog(context)
    return render(request, 'pages/articles.html', context)


def Article_detail(request, slug):
    try:
        page = Page.objects.get(name=slug)
    except:
        page = Page.objects.get(name='default')
    if (Article.objects.filter(slug=slug).exists()):
        articles = Article.objects.get(slug=slug)
        context = {'article': articles, 'page': page}
        menuBlog(context)
        if (articles.draft == False):
            return render(request, 'pages/article.html', context)
        else:
            return redirect(reverse('core:articles'))
    else:
            return redirect(reverse('core:articles'))

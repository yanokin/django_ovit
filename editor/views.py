from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from core.models import Article, Page, Contact
from django.forms.models import model_to_dict
from .forms import ArticleForm, PageForm


def loginView(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(reverse('editor:editorHome'))
        else:
            return render(request, 'pages/login.html', {'error': 'Имя или пароль введены не верно'})
    return render(request, 'pages/login.html')


@login_required
def editorHome(request):
    return render(request, 'pages/editorHome.html')


@login_required
def createArticle(request):
    form = ArticleForm()
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            pageData = Page.objects.get(kind = 'default')
            pageData = model_to_dict(pageData)
            del pageData['id']
            pageData['name'] = form.cleaned_data['slug']
            pageData['title'] = form.cleaned_data['title']
            pageData['kind'] = 'article'   
            new_page = Page.objects.create(**pageData)
            new_page.save()
            form.save()     
            return redirect(reverse('editor:listArticle'))
        else:
            return render(request, 'pages/editorArticle.html', {'form': form})
    else:
        title = "Создать статью"
        return render(request, 'pages/editorArticle.html', {'form': form})


@login_required
def listArticle(request):
    articles = Article.objects.all()
    return render(request, 'pages/listArticle.html', {'articles': articles})


@login_required
def editArticle(request, id):
    formData = Article.objects.get(id=id)
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=formData)
        pageData = Page.objects.get(name = formData.slug)
        pageData.name = form['slug'].value()
        pageData.save()
        form.save()
        return redirect(reverse('editor:listArticle'))
    else:
        form = ArticleForm(instance=formData)
        return render(request, 'pages/editorArticle.html', {'form': form})


@login_required
def deleteArticle(request, id):
    formData = Article.objects.get(id=id)
    formData.delete()
    pageData = Page.objects.get(name = formData.slug)
    pageData.delete()
    return redirect(reverse('editor:listArticle'))
    # else:
    #     title = "Редактировать статью"
    #     form = ArticleForm(instance=formData)
    #     return render(request, 'pages/editorArticle.html', { 'form': form })


@login_required
def listPage(request):
    pages = Page.objects.order_by('title')
    pages_url = dict()
    for page_url in Page.objects.all():
        if page_url.kind == 'self':
            pages_url[Page.objects.get(
                id=page_url.id).name] = 'core:' + page_url.name
        elif page_url.kind == 'article':
            pages_url[Page.objects.get(id=page_url.id).name] = 'core:article'
        else:
            pages_url[Page.objects.get(id=page_url.id).name] = 'core:index'

    page_url_views = dict()
    for page_url_view in Page.objects.all():
        if page_url_view.kind == 'self':
            page_url_views[Page.objects.get(id=page_url_view.id).name] = reverse(
                'core:' + page_url_view.name)
        elif page_url_view.kind == 'article':
            page_url_views[Page.objects.get(id=page_url_view.id).name] = reverse(
                'core:article', kwargs={'slug': page_url_view.name})
        else:
            page_url_views[Page.objects.get(
                id=page_url_view.id).name] = reverse('core:index')
    context = {'pages': pages, 'pages_url': pages_url,
               'page_url_views': page_url_views}
    return render(request, 'pages/listPage.html', context)


@login_required
def editPage(request, id):
    formData = Page.objects.get(id=id)
    if request.method == 'POST':
        form = PageForm(request.POST, instance=formData)
        form.save()
        return redirect(reverse('editor:listPage'))
    else:
        form = PageForm(instance=formData)
        return render(request, 'pages/editPage.html', {'form': form})

@login_required
def feedbackList(request):
    feedbacks = Contact.objects.all()
    return render(request, 'pages/feedbackList.html', {'feedbacks': feedbacks})
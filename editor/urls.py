from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

from . import views

app_name = "editor"
urlpatterns = [
    path("login/", views.loginView, name="login"),
    path('', views.editorHome, name='editorHome'), 
    path('create-article/', views.createArticle, name='createArticle'),
    path('edit-article/<id>/', views.editArticle, name='editArticle'),
    path('articles-list/', views.listArticle, name='listArticle'),
    path('delete-article/<id>/', views.deleteArticle, name='deleteArticle'),
    path('pages-list/', views.listPage, name='listPage'),
    path('edit-page-info/<id>/', views.editPage, name='editPage'),
    path('feedback-list/', views.feedbackList, name='feedbackList')
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
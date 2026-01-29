from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

from . import views

app_name = "core"
urlpatterns = [
    path("editor/", include("editor.urls")),
    path("", views.IndexView, name="index"),
    path("smart-home/", views.SmartHome, name="smartHome"),
    path("web-development/", views.WebDevelopment, name="webDevelopment"),
    path("services-1c/", views.Services1C, name="services1C"),
    path('articles/', views.Articles, name='articles'),
    path('articles/<slug:slug>/', views.Article_detail, name='article'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
 
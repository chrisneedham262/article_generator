from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('generate/', views.upload_and_generate, name='upload_and_generate'),
    path('delete/<int:article_id>/', views.delete_article, name='delete_article'),
    path('clear/', views.clear_all_articles, name='clear_all_articles'),
]


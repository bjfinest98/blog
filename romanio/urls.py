
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('article/', views.Article_detail, name="article_details"),
    path('category/', views.Category_article, name="category_articles"),

]
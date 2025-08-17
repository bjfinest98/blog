from django.shortcuts import render
from .models import Article,Category

# Create your views here.\
def home(request):
    stories = Article.objects.filter(is_published=True).order_by('-pub_date')
    banner = Article.objects.filter(is_published=True).order_by('-pub_date')[:1]
    legal_news = Article.objects.filter(category__name="Sports", is_published=True).order_by('-pub_date')[:5]
    categories = Category.objects.all()
    carosel_news = Article.objects.filter(category__name="Sports", is_published=True).order_by('-pub_date')[:8]
    sport_news = Article.objects.filter(category__name="Sports", is_published=True).order_by('-pub_date')[:5]
    grid_news = Article.objects.filter(category__name="Sports", is_published=True).order_by('-pub_date')[:3]
    slide_news = Article.objects.filter(category__name="Sports", is_published=True).order_by('-pub_date')[:5]
    return render(request, 'home.html', {'stories': stories, 'categories': categories, 'sport_news': sport_news,'banner':banner,'legal_news':legal_news,'slide_news': slide_news,'carosel_news':carosel_news,'grid_news':grid_news})



def Article_detail(request):
    return render(request,'article_details.html')


def Category_article(request):
    return render(request,'category_article.html')







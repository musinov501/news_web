from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest, HttpResponse
from .models import Category, News, Comment
from .forms import CommentForm, NewsForm
from django.contrib import messages


def home(request: HttpRequest):
    newses = News.objects.all()
    categories = Category.objects.all()
    context = {
        "newses": newses,
        "categories": categories,
        "title": "Barcha maqolalar"
    }
    return render(request, "news/index.html", context=context)


def news_by_category(request: HttpRequest, category_id: int):
    newses = News.objects.filter(category_id = category_id)
    categories = Category.objects.all()
    context = {
        "newses": newses,
        "categories": categories,
        "title": get_object_or_404(Category, pk=category_id).name
    }
    return render(request, "news/index.html", context)


def show_in_detail(request: HttpRequest, pk: int):
        categories = Category.objects.all()
        news = get_object_or_404(News, pk=pk, published = True)
        comments = Comment.objects.filter(news=news)


        news.views += 1
        news.save()


        context = {
            "news": news,
            "categories": categories,
            "title": news.title,
            'form': CommentForm(),
            'comments': comments
        }
        return render(request, "news/news-detail.html", context)



def save_comment(request: HttpRequest, news_id):
    if request.method == "POST":
        form = CommentForm(data=request.POST)
        if form.is_valid():
            Comment.objects.create(
                text = request.POST.get("text"),
                news_id = news_id,
                user = request.user
            )

    return redirect("news_detail", pk = news_id)


def save_news(request: HttpRequest):
    if request.user.is_staff:
        if request.method == "POST":
            form = NewsForm(data=request.POST, files = request.FILES)
            if form.is_valid():
                news = form.save()
                messages.success(request, "Maqola muvaffaqiyatli qo'shildi!!!")
                return redirect("news_detail", pk = news.pk)
        else:
            form = NewsForm()
        context = {
            'form': form
        }
        return render(request, "news/add-news.html", context)
    else:
        return redirect("home")


def update_news(request, pk: int):
    news = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        form = NewsForm(data=request.POST, files=request.FILES, instance=news)
        if form.is_valid():
            news = form.save()
            return redirect("news_detail", pk=news.pk)

    else:
        form = NewsForm(instance=news)
    context = {
        'form': form
    }
    return render(request, 'news/add-news.html', context)



def delete_news(request, pk: int):
    news = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        news.delete()
        return redirect('home')
    else:
        context = {
            'title': news.title
        }
        return render(request, 'news/confirm-delete.html', context)









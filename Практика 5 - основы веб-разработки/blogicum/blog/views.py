from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Post, Category


def get_published_posts():
    """Возвращает QuerySet опубликованных постов."""
    return Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True
    ).select_related('author', 'location', 'category')  # <-- Оптимизация


def index(request):
    post_list = get_published_posts()[:5]
    return render(request, 'blog/index.html', {'post_list': post_list})


def post_detail(request, id):
    post = get_object_or_404(
        get_published_posts(),
        pk=id
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    # Используем related_name 'posts' и фильтруем
    post_list = category.posts.filter(
        is_published=True,
        pub_date__lte=timezone.now()
    ).select_related('author', 'location', 'category')

    return render(request, 'blog/category.html', {
        'category': category,
        'post_list': post_list
    })

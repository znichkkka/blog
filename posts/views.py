from django.db.models import QuerySet
from django.shortcuts import get_object_or_404, render
from django.http import HttpRequest, HttpResponse

from .models import Post

def index(request: HttpRequest) -> HttpResponse:
    posts: QuerySet['Post'] = Post.objects.all()
    return render(request,'posts/index.html', {'posts' : posts})


def detail(request: HttpRequest, post_id: int) -> HttpResponse:
    post: Post = get_object_or_404(Post, id=post_id)
    return render(request, 'posts/detail.html', {'post' : post})

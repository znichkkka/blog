from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView

from .forms import PostForm
from .models import Post


class PostListView(ListView):
    model = Post
    template_name = 'posts/index.html'
    context_object_name = 'posts'
    paginate_by = 4
    ordering = ['-created_at', '-pk']


class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/detail.html'
    pk_url_kwarg = 'post_id'
    context_object_name = 'post'


class OwnedPostMixin(LoginRequiredMixin):
    model = Post
    pk_url_kwarg = 'post_id'

    def get_queryset(self):
        return super().get_queryset().filter(author=self.request.user)


class MyPostView(OwnedPostMixin, ListView):
    template_name = 'posts/my_posts.html'
    ordering = ['-created_at', '-pk']


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('posts:index')

    def form_valid(self, form) -> HttpResponse:
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(OwnedPostMixin, UpdateView):
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('posts:index')
    http_method_names = ['get', 'post', 'head', 'options']


class PostDeleteView(OwnedPostMixin, DeleteView):
    template_name = 'posts/post_confirm_delete.html'
    success_url = reverse_lazy('posts:index')
    http_method_names = ['get', 'post']

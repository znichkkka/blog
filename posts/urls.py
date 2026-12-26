from django.urls import path

from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.PostListView.as_view(), name='index'),
    path('mine/', views.MyPostView.as_view(), name='mine'),
    path('<int:post_id>/', views.PostDetailView.as_view(), name='detail'),
    path('create/', views.PostCreateView.as_view(), name='create'),
    path('<int:post_id>/edit/', views.PostUpdateView.as_view(), name='edit'),
    path('<int:post_id>/delete/', views.PostDeleteView.as_view(), name='delete'),

]
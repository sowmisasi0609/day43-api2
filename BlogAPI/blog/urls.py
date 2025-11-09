from django.urls import path
from .views import BlogPostListCreateView, BlogPostDetailView, get_comments_for_post

urlpatterns = [
    path('blogs/', BlogPostListCreateView.as_view(), name='blog-list'),
    path('blogs/<int:pk>/', BlogPostDetailView.as_view(), name='blog-detail'),
    path('blogs/<int:post_id>/comments/', get_comments_for_post, name='blog-comments'),
]

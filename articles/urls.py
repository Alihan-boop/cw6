from django.urls import path
from .views import (
    ArticleListView,
    ArticleDetailView,
    CommentListCreateView,
    CommentDetailView
)

urlpatterns = [
    path('articles/', ArticleListView.as_view()),
    path('articles/<int:pk>/', ArticleDetailView.as_view()),
    path('articles/<int:article_id>/comments/', CommentListCreateView.as_view()),
    path('comments/<int:pk>/', CommentDetailView.as_view()),
]

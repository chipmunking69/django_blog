from django.urls import path
from .views import CommentListAPIView, CommentDetailAPIView, CommentCreateAPIView, CommentUpdateAPIView, CommentDeleteAPIView

urlpatterns = [
    path('comments', CommentListAPIView.as_view(), name='comment-list'),
    path('comment/<int:pk>', CommentDetailAPIView.as_view(), name='comment-detail'),
    path('comment/create', CommentCreateAPIView.as_view(), name='comment-create'),
    path('comment/update/<int:pk>', CommentUpdateAPIView.as_view(), name='comment-update'),
    path('comment/delete/<int:pk>', CommentDeleteAPIView.as_view(), name='comment-delete'),
]
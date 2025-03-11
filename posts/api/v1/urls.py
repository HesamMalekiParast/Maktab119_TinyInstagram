from django.urls import path

from .views import PostListCreateAPIView, PostDeleteAPIView, PostUpdateAPIView, CommentAPIView, LikePostAPIView, \
    AllPostsAPIView

urlpatterns = [
    path('user-posts/', PostListCreateAPIView.as_view(), name='post-list-create'),
    path('user-posts/<int:post_id>/delete/', PostDeleteAPIView.as_view(), name='delete-post'),
    path('user-posts/<int:post_id>/update/', PostUpdateAPIView.as_view(), name='update-post'),
    path('posts/<int:post_id>/comments/', CommentAPIView.as_view(), name='post-comments'),
    path('posts/<int:post_id>/like/', LikePostAPIView.as_view(), name='post-like'),
    path('all-posts/', AllPostsAPIView.as_view(), name='all-post'),
]
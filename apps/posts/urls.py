from django.urls import path

from apps.posts.views import *

app_name = 'posts'

urlpatterns = [
    path('api/posts/', PostCreateView.as_view(), name='post-list-create'),
    path('api/posts/<int:pk>/like/', LikePostAPIView.as_view(), name='post-like'),
    path('api/posts/<int:pk>/comment/', CommentAPIView.as_view(), name='post-comment'),
    path('api/my-posts/', MyPostsAPIView.as_view(), name='my-posts'),
]
from django.urls import path
from apps.accounts.views import *

app_name = 'accounts'

urlpatterns = [
    path('api/register/', RegisterAPIView.as_view(), name='register'),
    path('api/profile/<int:pk>/', ProfileAPIView.as_view(), name='profile-detail'),
    path('api/profile/update/', ProfileUpdateAPIView.as_view(), name='profile-update'),
    path('api/follow/<int:pk>/', FollowAPIView.as_view(), name='follow'),
]

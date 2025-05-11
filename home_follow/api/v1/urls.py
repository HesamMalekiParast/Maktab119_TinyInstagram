from django.urls import path
from .views import UserProfileAPIView, UserProfileUpdateAPIView, UserSearchView, FollowUnfollowView, FollowingListView, \
    FollowersListView

urlpatterns = [
    path('user-profile/', UserProfileAPIView.as_view(), name='user-profile'),
    path('update-profile/', UserProfileUpdateAPIView.as_view(), name='edit-profile'),
    path('search-users/', UserSearchView.as_view(), name='search-users'),
    path('follow/<int:user_id>/', FollowUnfollowView.as_view(), name='follow-unfollow'),
    path('following/', FollowingListView.as_view(), name='following-list'),
    path('followers/', FollowersListView.as_view(), name='followers-list'),
]

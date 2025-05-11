from rest_framework import status
from rest_framework.filters import SearchFilter
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from accounts.models import CustomUser
from .serializer import UserProfileSerializer
from home_follow.models import Follow
from .serializer import FollowSerializer




class UserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        serializer = UserProfileSerializer(user,context={'request': request})
        print(serializer.data)
        return Response(serializer.data)

class UserProfileUpdateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request):
        user = request.user
        serializer = UserProfileSerializer(user, data=request.data, partial=True, context={'request': request})

        if serializer.is_valid():
            serializer.save()
            return Response({"detail": "Profile updated successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserSearchView(ListAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter]
    search_fields = ['username', 'full_name']


class FollowUnfollowView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, user_id):
        """
        Create a follow relationship:
        - Returns an error if the user tries to follow themselves.
        - Creates a new follow record if it doesn't already exist.
        """
        try:
            user_to_follow = CustomUser.objects.get(id=user_id)
        except CustomUser.DoesNotExist:
            return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)

        # Prevent self-following
        if request.user == user_to_follow:
            return Response({"error": "You cannot follow yourself."}, status=status.HTTP_400_BAD_REQUEST)

        # Get or create a follow relationship
        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )
        if created:
            # Your model's custom method can be triggered here if needed
            return Response({"message": f"You are now following {user_to_follow.username}."},
                            status=status.HTTP_201_CREATED)
        else:
            return Response({"message": "You are already following this user."}, status=status.HTTP_200_OK)

    def delete(self, request, user_id):
        """
        Delete the follow relationship (i.e. unfollow the user).
        """
        try:
            follow = Follow.objects.get(follower=request.user, following__id=user_id)
            follow.delete()
            return Response({"message": "You have unfollowed the user."}, status=status.HTTP_204_NO_CONTENT)
        except Follow.DoesNotExist:
            return Response({"error": "Follow relationship not found."}, status=status.HTTP_404_NOT_FOUND)


class FollowingListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        List all users the authenticated user is following.
        """
        follows = Follow.objects.filter(follower=request.user)
        serializer = FollowSerializer(follows, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)


class FollowersListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        List all users who follow the authenticated user.
        """
        followers = Follow.objects.filter(following=request.user)
        serializer = FollowSerializer(followers, many=True, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)

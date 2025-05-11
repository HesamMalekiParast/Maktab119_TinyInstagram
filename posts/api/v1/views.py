from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated, AllowAny
from posts.models import Posts, Comments, Likes
from .serializer import PostSerializer, CommentSerializer, LikeSerializer, AllPostsSerializer

class PostListCreateAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        # If a user is authenticated, show only their posts in their profile
        if request.user.is_authenticated:
            posts = Posts.objects.filter(user=request.user).order_by('-created_at')
            serializer = PostSerializer(posts, many=True, context={'request': request})
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(status=status.HTTP_401_UNAUTHORIZED)

    def post(self, request):
        serializer = PostSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save(user=request.user)  # assign the logged-in user
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PostDeleteAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def delete(self, request, post_id):
        try:
            post = Posts.objects.get(id=post_id, user=request.user)
            post.delete()
            return Response({"message":"post deleted"},status=status.HTTP_200_OK)
        except Posts.DoesNotExist:
            return Response({"message":"post not found"},status=status.HTTP_404_NOT_FOUND)


class PostUpdateAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def patch(self, request, post_id):
        try:
            post = Posts.objects.get(id=post_id, user=request.user)
        except Posts.DoesNotExist:
            return Response({"message": "post not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = PostSerializer(post, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CommentAPIView(APIView):
    """Handles viewing and adding comments."""
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, post_id):
        """Fetch all comments for a given post."""
        try:
            post = Posts.objects.get(id=post_id)
            comments = Comments.objects.filter(post=post).order_by('-created_at')
            serializer = CommentSerializer(comments, many=True)
            return Response(serializer.data)
        except Posts.DoesNotExist:
            return Response({"message": "Post not found"}, status=status.HTTP_404_NOT_FOUND)

    def post(self, request, post_id):
        """Allow authenticated users to add comments."""
        try:
            post = Posts.objects.get(id=post_id)
            data = request.data.copy()
            data['post'] = post.id  # Ensure the post ID is included in the data
            serializer = CommentSerializer(data=data, context={'request': request})
            if serializer.is_valid():
                serializer.save(user=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Posts.DoesNotExist:
            return Response({"message": "Post not found"}, status=status.HTTP_404_NOT_FOUND)


class LikePostAPIView(APIView):
    def post(self, request, post_id):
        post = get_object_or_404(Posts, id=post_id)
        print(f"User: {request.user}, Post: {post.id}")

        like, created = Likes.objects.get_or_create(user=request.user, post=post)

        if not created:
            print("Deleting like:", like.id)
            like.delete()
            return Response({"message": "Post unliked"}, status=status.HTTP_200_OK)

        print("Creating like:", like.id)
        return Response({"message": "Post liked"}, status=status.HTTP_201_CREATED)

class AllPostsAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request):
        all_posts = Posts.objects.all().order_by('-created_at')
        serializer = AllPostsSerializer(all_posts, many=True, context={'request': request})
        return Response(serializer.data)


    def post(self, request):
        serializer = AllPostsSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save(user=request.user)  # assign the logged-in user
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

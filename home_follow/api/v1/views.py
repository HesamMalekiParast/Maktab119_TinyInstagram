from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .serializer import UserProfileSerializer


# API View to get logged-in user details
class UserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Ensure only authenticated users can access

    def get(self, request):
        user = request.user  # Get the logged-in user
        serializer = UserProfileSerializer(user)  # Serialize user data
        print(serializer.data)
        return Response(serializer.data)  # Return user info
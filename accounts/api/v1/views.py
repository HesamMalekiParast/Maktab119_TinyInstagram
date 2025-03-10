from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import login, logout
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from .serializer import RegisterSerializer, LoginSerializer, UsersSerializer, VerifyAccountSerializer
from accounts.models import CustomUser
from accounts.utils import send_otp_email

class RegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save() # Save the user and get the user object
            send_otp_email(user.email)
            return Response({"message": "Registration successful! Check your email."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data
            login(request, user)  # Log the user in
            return Response({"message": "Login successful!", "user": {"email": user.email, "username": user.username}},
                            status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        logout(request)  # This will log out the user by clearing the session
        print(logout(request))
        return Response({"message": "Logged out successfully"}, status=200)


class VerifyOtpAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            serializer = VerifyAccountSerializer(data=request.data)

            if serializer.is_valid():
                email = serializer.validated_data['email']
                otp = serializer.validated_data['otp']

                user = CustomUser.objects.filter(email=email)

                if not user.exists():
                    return Response({"message": "Email not found"}, status=status.HTTP_404_NOT_FOUND)

                user = user.first()

                if user.otp != otp:
                    return Response({"message": "Invalid OTP"}, status=status.HTTP_403_FORBIDDEN)

                user.is_verified = True
                user.save()

                return Response({'status': 200, 'message': 'Registration successful! Check your email.'}, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({'status': 400, 'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ListUsersAPIView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        users = CustomUser.objects.all()
        serializer = UsersSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


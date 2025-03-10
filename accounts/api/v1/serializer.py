from rest_framework import serializers
from accounts.models import CustomUser
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):
    confirmed_password = serializers.CharField(write_only=True, min_length=6)
    password = serializers.CharField(write_only=True, min_length=6,)

    class Meta:
        model = CustomUser
        fields = ["email", "username", "full_name", "is_verified", "password", "confirmed_password"]

    def validate(self, data):
        """Ensure passwords match and email is unique"""
        if data["password"] != data["confirmed_password"]:
            raise serializers.ValidationError({"confirmed_password": "Passwords do not match"})

        # Ensure email is unique (case-insensitive)
        if CustomUser.objects.filter(email__iexact=data["email"]).exists():
            raise serializers.ValidationError({"email": "Email is already registered"})

        # Ensure username is unique
        if CustomUser.objects.filter(username__iexact=data["username"]).exists():
            raise serializers.ValidationError({"username": "Username is already registered"})

        return data

    def create(self, validated_data):
        validated_data.pop("confirmed_password")  # Remove before saving
        user = CustomUser.objects.create_user(
            email=validated_data["email"].lower(),  # Save email in lowercase
            username=validated_data["username"],
            full_name=validated_data["full_name"],
            password=validated_data["password"]
        )
        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        """Authenticate user with email instead of username"""
        email = data["email"].lower()  # Ensure case-insensitive email authentication
        password = data["password"]

        user = authenticate(username=email, password=password)  # `authenticate` expects `username`

        if user is None or not user.is_active:
            raise serializers.ValidationError("Invalid email or password")

        return user


class VerifyAccountSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField()


class UsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = "__all__"

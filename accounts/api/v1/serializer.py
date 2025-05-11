from rest_framework import serializers
from accounts.models import CustomUser
from django.contrib.auth import authenticate
import re

class RegisterSerializer(serializers.ModelSerializer):
    confirmed_password = serializers.CharField(write_only=True, min_length=6)
    password = serializers.CharField(write_only=True, min_length=6,)

    class Meta:
        model = CustomUser
        fields = ["email", "username", "full_name", "is_verified", "password", "confirmed_password"]

    def strong_password(self, password):
        # Check if the password contains spaces or newlines
        if re.search(r"[\s\n]", password):
            raise serializers.ValidationError("Password cannot contain spaces or newlines!")

        # Check if the password length is between 8 and 20 characters
        if len(password) < 8 or len(password) > 20:
            raise serializers.ValidationError("Password length must be between 8 and 20 characters!")

        # Ensure the password has at least one lowercase letter
        if not re.search(r"[a-z]", password):
            raise serializers.ValidationError("Password must contain at least one lowercase letter.")

        # Ensure the password has at least one uppercase letter
        if not re.search(r"[A-Z]", password):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")

        # Ensure the password has at least one digit
        if not re.search(r"\d", password):
            raise serializers.ValidationError("Password must contain at least one digit.")

        # Ensure the password has at least one special character
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            raise serializers.ValidationError("Password must contain at least one special character.")

        # Check for occurrence of same character repeating three or more times in a row
        if re.search(r"(.)\1\1", password):
            raise serializers.ValidationError("Weak Password: Same character repeats three or more times in a row.")

        # Check for occurrence of repeating string patterns (minimum of two characters)
        if re.search(r"(..)(.*?)\1", password):
            raise serializers.ValidationError("Weak Password: Same string pattern repeats.")

        return "Strong Password!"  # If all checks pass

    def validate(self, data):

            password = data.get("password")
            self.strong_password(password)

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

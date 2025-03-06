from rest_framework import serializers
from accounts.models import CustomUser



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('username', 'full_name', 'bio', 'profile_pic')
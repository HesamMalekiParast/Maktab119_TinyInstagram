from rest_framework import serializers
from accounts.models import CustomUser



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username', 'full_name', 'bio', 'profile_pic',]

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image:
            return request.build_absolute_uri(obj.image.url) if request else f"{obj.image.url}"
        return None

    def validate_profile_pic(self, value):
        """
        This function is for update profile pic ,If the user already has a profile picture and is uploading a new one
        """
        user = self.context['request'].user
        if user.profile_pic and value and user.profile_pic != value:
            user.profile_pic.delete()  # Delete old profile picture if new one is uploaded.
        return value
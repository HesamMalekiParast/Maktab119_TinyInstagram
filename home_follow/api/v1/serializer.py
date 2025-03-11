from rest_framework import serializers
from accounts.models import CustomUser
from posts.models import Posts



class UserProfileSerializer(serializers.ModelSerializer):
    posts_count = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = ['username', 'full_name', 'bio', 'profile_pic','posts_count']

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image:
            return request.build_absolute_uri(obj.image.url) if request else f"{obj.image.url}"
        return None

    def default_profile_picture(self, validated_data):
        # Ensure profile_pic is set to default if not provided
        if 'profile_pic' not in validated_data:
            validated_data['profile_pic'] = 'profile_pic/default.png'
        return super().create(validated_data)

    def validate_profile_pic(self, value):
        """
        This function is for update profile pic ,If the user already has a profile picture and is uploading a new one
        """
        user = self.context['request'].user
        if user.profile_pic and value and user.profile_pic != value:
            user.profile_pic.delete()  # Delete old profile picture if new one is uploaded.
        return value

    def get_posts_count(self, obj):
        return Posts.objects.filter(user=obj).count()
from rest_framework import serializers
from accounts.models import CustomUser
from posts.models import Posts
from home_follow.models import Follow



class UserProfileSerializer(serializers.ModelSerializer):
    posts_count = serializers.SerializerMethodField()
    followers_count = serializers.IntegerField(source="follower.count", read_only=True)
    followings_count = serializers.IntegerField(source="following.count", read_only=True)
    is_followed = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = ['id','username', 'full_name', 'bio', 'profile_pic','posts_count', 'followers_count', 'followings_count','is_followed']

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

    def get_is_followed(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Follow.objects.filter(follower=request.user, following=obj).exists()
        return False

    def get_posts_count(self, obj):
        return Posts.objects.filter(user=obj).count()

    def get_followers_count(self, obj):
        return obj.follower_set.count()

    def get_followings_count(self, obj):
        return obj.following_set.count()


class FollowSerializer(serializers.ModelSerializer):
    follower = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Follow
        fields = ['id', 'follower', 'following', 'created_at']
        read_only_fields = ['created_at']

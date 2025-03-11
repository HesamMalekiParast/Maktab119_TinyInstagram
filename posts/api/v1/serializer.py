from rest_framework import serializers
from posts.models import Posts, Comments, Likes


class PostSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    comments_count = serializers.IntegerField(source="comments.count", read_only=True)
    likes_count = serializers.IntegerField(source="likes.count", read_only=True)  # Added like count

    class Meta:
        model = Posts
        fields = ['id', 'user', 'caption' ,'image_field', 'created_at', 'updated_at','comments_count','likes_count']


    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image_field:
            return request.build_absolute_uri(obj.image_field.url) if request else f"{obj.image_field.url}"
        return None

    def get_likes_count(self, obj):
        # Assumes your Like model has a ForeignKey to Posts
        return obj.like_set.count()

    def get_comments_count(self, obj):
        # Assumes your Comment model has a ForeignKey to Posts
        return obj.comment_set.count()



class CommentSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Comments
        fields = ['id', 'user', 'post', 'comment', 'created_at', 'updated_at']


class LikeSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Likes
        fields = ['id', 'user', 'post']


class AllPostsSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    profile_pic = serializers.SerializerMethodField()
    comments_count = serializers.IntegerField(source="comments.count", read_only=True)
    likes_count = serializers.IntegerField(source="likes.count", read_only=True)  # Added like count

    class Meta:
        model = Posts
        fields = ['id','user', 'profile_pic', 'caption', 'image_field', 'created_at', 'updated_at','comments_count','likes_count']

    def get_profile_pic(self, obj):
        # Check if the profile_pic field has a file associated with it
        if obj.user.profile_pic and hasattr(obj.user.profile_pic, 'url'):
            request = self.context.get('request')
            return request.build_absolute_uri(obj.user.profile_pic.url) if request else obj.user.profile_pic.url
        return None

    def get_likes_count(self, obj):
        # Assumes your Like model has a ForeignKey to Posts
        return obj.like_set.count()

    def get_comments_count(self, obj):
        # Assumes your Comment model has a ForeignKey to Posts
        return obj.comment_set.count()

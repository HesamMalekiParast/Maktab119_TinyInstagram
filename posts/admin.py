from django.contrib import admin
from .models import Posts, Comments, Likes


@admin.register(Posts)
class PostsAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'user_username', 'user_email', 'caption', 'image_field', 'created_at')
    search_fields = ('user__id', 'user__username', 'user__email', 'caption')
    list_filter = ('created_at', 'user')
    readonly_fields = ('created_at', 'updated_at')

    def user_id(self, obj):
        return obj.user.id
    user_id.admin_order_field = 'user__id'

    def user_username(self, obj):
        return obj.user.username
    user_username.admin_order_field = 'user__username'

    def user_email(self, obj):
        return obj.user.email
    user_email.admin_order_field = 'user__email'

@admin.register(Comments)
class CommentsAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'user_username', 'user_email', 'post', 'comment', 'created_at')
    search_fields = ('user__id', 'user__username', 'user__email', 'post__caption', 'comment')
    list_filter = ('created_at', 'user', 'post')
    readonly_fields = ('created_at', 'updated_at')

    def user_id(self, obj):
        return obj.user.id
    user_id.admin_order_field = 'user__id'

    def user_username(self, obj):
        return obj.user.username
    user_username.admin_order_field = 'user__username'

    def user_email(self, obj):
        return obj.user.email
    user_email.admin_order_field = 'user__email'

@admin.register(Likes)
class LikesAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'user_username', 'user_email', 'post')
    search_fields = ('user__id', 'user__username', 'user__email', 'post__caption')
    list_filter = ('post',)
    readonly_fields = ('user', 'post')

    def user_id(self, obj):
        return obj.user.id
    user_id.admin_order_field = 'user__id'

    def user_username(self, obj):
        return obj.user.username
    user_username.admin_order_field = 'user__username'

    def user_email(self, obj):
        return obj.user.email
    user_email.admin_order_field = 'user__email'

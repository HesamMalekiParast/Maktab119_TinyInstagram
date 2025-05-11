from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, AdminUser, ClientUser


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = (
        "id", "email", "username", "full_name", "bio", "profile_pic", "is_private",
        "is_verified", "otp", "is_active", "is_superuser", "is_staff", "created_at", "updated_at"
    )
    list_filter = ("is_superuser", "is_staff", "is_active", "is_private")
    search_fields = ("email", "username")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Personal Info", {"fields": ("full_name", "bio", "profile_pic", "is_private", "is_verified", "otp")}),
        ("Permissions", {"fields": ("is_superuser", "is_staff", "is_active", "groups", "user_permissions")}),
    )

    exclude = ('created_at', 'updated_at')

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "is_staff", "is_superuser", "is_active", "groups", "user_permissions"),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request)

class AdminUserAdmin(UserAdmin):
    model = AdminUser
    list_display = (
        "id", "email", "username", "full_name", "is_active", "is_superuser",
        "is_staff", "created_at", "updated_at"
    )
    search_fields = ("email", "username")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Personal Info", {"fields": ("full_name", "bio", "profile_pic", "is_private")}),
        ("Permissions", {"fields": ("is_superuser", "is_staff", "is_active", "groups", "user_permissions")}),
    )

    exclude = ('created_at', 'updated_at')  # Exclude non-editable fields

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "is_staff", "is_superuser", "is_active", "groups", "user_permissions"),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).filter(is_staff=True, is_superuser=False)


class ClientUserAdmin(UserAdmin):
    model = ClientUser
    list_display = (
        "id", "email", "username", "full_name", "is_active", "is_superuser",
        "is_staff", "created_at", "updated_at"
    )
    search_fields = ("email", "username")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Personal Info", {"fields": ("full_name", "bio", "profile_pic", "is_private")}),
        ("Permissions", {"fields": ("is_superuser", "is_staff", "is_active", "groups", "user_permissions")}),
    )

    exclude = ('created_at', 'updated_at')  # Exclude non-editable fields

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "is_staff", "is_superuser", "is_active", "groups", "user_permissions"),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).filter(is_staff=False, is_superuser=False)


# Register the models with their respective admin classes
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(AdminUser, AdminUserAdmin)
admin.site.register(ClientUser, ClientUserAdmin)
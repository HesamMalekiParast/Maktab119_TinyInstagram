from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from accounts.models import CustomUser, CashierUser, ClientUser


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("id", "email", "username", "is_superuser", "is_staff", "is_active")
    list_filter = ("is_superuser", "is_staff", "is_active")
    search_fields = ("email", "username")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Permissions", {"fields": ("is_superuser", "is_staff", "is_active", "groups", "user_permissions")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "is_staff", "is_superuser", "is_active", "groups", "user_permissions"),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request)


class CashierUserAdmin(UserAdmin):
    model = CashierUser
    list_display = ("id", "email", "username", "is_staff", "is_superuser")
    search_fields = ("email", "username")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Permissions", {"fields": ("is_superuser", "is_staff", "is_active", "groups", "user_permissions")}),
    )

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
    list_display = ("id", "email", "username", "is_staff", "is_superuser")
    search_fields = ("email", "username")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Permissions", {"fields": ("is_superuser", "is_staff", "is_active", "groups", "user_permissions")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2", "is_staff", "is_superuser", "is_active", "groups", "user_permissions"),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).filter(is_staff=False, is_superuser=False)


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(CashierUser, CashierUserAdmin)
admin.site.register(ClientUser, ClientUserAdmin)

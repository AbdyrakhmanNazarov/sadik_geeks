from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = (
        "id",
        "email",
        "username",
        "phone_number",
        "role",
        "age",
        "is_staff",
        "colored_status",
        "created_at",
    )
    search_fields = ("email", "username", "phone_number")
    list_filter = ("role", "is_staff", "is_superuser", "created_at")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "last_login")
    fieldsets = (
        ("Основное", {
            "fields": ("email", "password")
        }),
        ("Личная информация", {
            "fields": ("username", "phone_number", "age")
        }),
        ("Права доступа", {
            "fields": (
                "role",
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),
        ("Даты", {
            "fields": ("last_login", "created_at")
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email",
                "username",
                "phone_number",
                "password1",
                "password2",
                "role",
                "is_staff",
                "is_superuser",
                "is_active",
            ),
        }),
    )

    def colored_status(self, obj):
        if obj.role == "admin":
            return format_html(
                '<span style="color: red; font-weight: bold;">Админ</span>'
            )
        return format_html(
            '<span style="color: green;">Пользователь</span>'
        )

    colored_status.short_description = "Статус"
from django.contrib import admin
from django.utils.html import format_html
from .models import Card


@admin.register(Card)
class CardAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "owner",
        "is_completed",
        "image_preview",
        "created_at",
    )

    list_display_links = ("title",)

    list_filter = (
        "is_completed",
        "created_at",
        "owner",
    )

    search_fields = (
        "title",
        "description",
        "owner__email",
        "owner__username",
    )

    list_editable = ("is_completed",)

    ordering = ("-created_at",)

    fieldsets = (
        ("Основная информация", {
            "fields": ("owner", "title", "description")
        }),
        ("Статус", {
            "fields": ("is_completed",)
        }),
        ("Изображение", {
            "fields": ("image", "image_preview")
        }),
        ("Дата", {
            "fields": ("created_at",),
            "classes": ("collapse",)
        }),
    )

    readonly_fields = ("created_at", "image_preview")

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="90" height="90" style="border-radius:12px; object-fit:cover;" />',
                obj.image.url
            )
        return "Нет изображения"

    image_preview.short_description = "Превью"
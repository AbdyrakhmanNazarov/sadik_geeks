from django.db import models
from django_resized import ResizedImageField
from django.conf import settings

class Card(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cards", verbose_name="Владелец")
    title = models.CharField(unique=True, max_length=155, verbose_name="Название карточки")
    description = models.TextField(max_length=1000, verbose_name="Описание")
    is_completed = models.BooleanField(verbose_name="Выполнено", default=False)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    image = ResizedImageField(
        size=[400, 400],
        crop=['middle', 'center'],
        quality=85,
        upload_to="images/todo/",
        verbose_name="Изображение",
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = "Карточка"
        verbose_name_plural = "Карточки"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
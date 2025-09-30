# bot/models.py
from django.db import models

class TelegramUser(models.Model):
    user_id = models.BigIntegerField()                        # ID пользователя в Telegram
    username = models.CharField(max_length=255, blank=True, null=True)  # Никнейм в Телеграм
    nickname = models.CharField(max_length=255, unique=True)  # Уникальный никнейм в системе
    created_at = models.DateTimeField(auto_now_add=True)      # Дата регистрации
    class Meta:
        unique_together = ('user_id', 'nickname')

    def __str__(self):
        return f"{self.nickname} ({self.user_id})"

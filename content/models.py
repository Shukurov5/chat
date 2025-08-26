from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Chat(models.Model):
    CHAT_TYPES = (
        ('private','Private'),
        ('group','Group')
    )
    name = models.CharField(max_length=100, verbose_name='Название чата')
    participants = models.ManyToManyField(User, related_name='chats')
    chat_type = models.CharField(max_length=10, choices=CHAT_TYPES, default='private')

    def __str__(self):
        return self.name or f'Chat {self.id}'

class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE,db_index=True)
    text = models.TextField(verbose_name='Сообщение')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время отправки',db_index=True)

    def __str__(self):
        return f'{self.sender} {self.text}'

    class Meta:
        ordering = ('created_at',)


# --------------------------
# Новые модели
# --------------------------

class Publication(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='publications')
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Содержание')

    image = models.ImageField(upload_to='stories_images/', blank=True, null=True)
    video = models.FileField(upload_to='stories_videos/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')

    def __str__(self):
        return f'{self.title} by {self.author}'


class Story(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='stories')
    content = models.TextField(verbose_name='Содержание сторис', blank=True)
    image = models.ImageField(upload_to='stories_images/', blank=True, null=True)
    video = models.FileField(upload_to='stories_videos/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    expires_at = models.DateTimeField(verbose_name='Дата удаления')  # для автоматического удаления через 24 часа

    def __str__(self):
        return f'Story by {self.author} at {self.created_at}'



class ChatParticipant(models.Model):
    chat = models.ForeignKey(Chat,on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('chat','user')
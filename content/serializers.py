from rest_framework import serializers
from .models import Chat, Message, Publication, Story


# --------------------------
# Существующие модели
# --------------------------

class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.username', read_only=True)

    class Meta:
        model = Message
        fields = ('id', 'sender_name', 'text')  # оставляем только text для ввода
        read_only_fields = ('id', 'sender_name')  # id и sender_name только для чтения


class ChatSerializer(serializers.ModelSerializer):
    last_message = serializers.SerializerMethodField()

    class Meta:
        model = Chat
        fields = ('id', 'name', 'last_message')

    def get_last_message(self, obj):
        message = obj.messages.last()
        if message:
            return MessageSerializer(message).data
        return None


class MessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ('text',)
        extra_kwargs = {
            'text': {'required': True}  # явно указываем, что поле обязательное
        }


# только поле text


# --------------------------
# Новые модели: Publication и Story
# --------------------------

class PublicationSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Publication
        fields = ['id', 'author', 'author_name', 'title', 'content', 'image', 'created_at']


class StorySerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Story
        fields = ['id', 'author', 'author_name', 'content', 'image', 'created_at', 'expires_at']

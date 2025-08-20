from django.urls import path
from .views import (
    ChatListView,
    MessageListView,
    MessageCreateView,
    PublicationListView,
    PublicationCreateView,
    StoryListView,
    StoryCreateView,
)

urlpatterns = [
    # Чаты
    path('', ChatListView.as_view(), name='chat-list'),

    # Сообщения
    path('<int:chat_id>/messages/', MessageListView.as_view(), name='message-list'),
    path('<int:chat_id>/messages/send/', MessageCreateView.as_view(), name='message-create'),

    # Публикации
    path('publications/', PublicationListView.as_view(), name='publication-list'),
    path('publications/create/', PublicationCreateView.as_view(), name='publication-create'),

    # Сторис
    path('stories/', StoryListView.as_view(), name='story-list'),
    path('stories/create/', StoryCreateView.as_view(), name='story-create'),
]

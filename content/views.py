from rest_framework import generics, permissions
from .models import Chat, Message, Publication, Story
from .serializers import ChatSerializer, MessageSerializer, PublicationSerializer, StorySerializer,MessageCreateSerializer

# --------------------------
# Существующие Chat и Message
# --------------------------

class ChatListView(generics.ListAPIView):
    serializer_class = ChatSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Chat.objects.filter(participants=self.request.user)


class MessageListView(generics.ListAPIView):
    serializer_class = MessageSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        chat_id = self.kwargs['chat_id']
        last_id = self.request.query_params.get('last_id')
        qs = Message.objects.filter(chat_id=chat_id)
        if last_id:
            qs = qs.filter(id__gt=last_id)
        return qs

class MessageCreateView(generics.CreateAPIView):
    serializer_class = MessageCreateSerializer  # <- используем новый сериализатор
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        chat_id = self.kwargs['chat_id']
        serializer.save(chat_id=chat_id, sender=self.request.user)





# --------------------------
# Новые Publication и Story
# --------------------------

class PublicationListView(generics.ListAPIView):
    serializer_class = PublicationSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Publication.objects.all().order_by('-created_at')


class PublicationCreateView(generics.CreateAPIView):
    serializer_class = PublicationSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class StoryListView(generics.ListAPIView):
    serializer_class = StorySerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Story.objects.all().order_by('-created_at')


class StoryCreateView(generics.CreateAPIView):
    serializer_class = StorySerializer
    permission_classes = (permissions.IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

import json
from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
from .models import Chat, Message


class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.room_name = str(self.scope['url_route']['kwargs']['chat_id'])
        self.room_group_name = f'chat_{self.room_name}'
        self.user = self.scope["user"]
        self.chat_id = self.scope['url_route']['kwargs']['chat_id']
        # Используем async_to_sync для синхронного кода
        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name,
            self.channel_name
        )

        self.accept()

    def disconnect(self, close_code):
        async_to_sync(self.channel_layer.group_discard)(
            self.room_group_name,
            self.channel_name
        )

    def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['message']
        username = self.user.username


        self.save_message(message)

        async_to_sync(self.channel_layer.group_send)(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': username
            }
        )

    def chat_message(self, event):
        message = event['message']
        username = event['username']


        # Отправляем сообщение WebSocket
        self.send(text_data=json.dumps({
            'message': message,
            'username': username
        }))

    def save_message(self, message):
        try:
            room = Chat.objects.get(pk=self.chat_id)
            Message.objects.create(
                chat_id_id=self.room_name,
                message=message,
                user_id_id=self.user.id
            )
            print("💾 Message saved to database")
        except Exception as e:
            print(f" Error saving message: {e}")
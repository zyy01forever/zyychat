import json
import random
from channels.generic.websocket import AsyncWebsocketConsumer


#single chat consumer
class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send(text_data=json.dumps({
            'message': 'Connected to chat server'
        }))

    async def receive(self, text_data=None, bytes_data=None):
        await self.send(text_data=json.dumps({
            'message': f'you have sent: {text_data}'
        }))

#group chat consumer
class GroupChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = 'chat_room_zyy'
        self.room_group_name = f'chat_{self.room_name}'
        self.user_name = f"User{random.randint(1, 1000)}"
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()
        await self.send(text_data=json.dumps({
            'message': 'Connected to group chat room√!'
        }))

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data['message']
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'user_name': self.user_name,
                'message': message
            }
        )

    async def chat_message(self, event):
        message = event['message']
        user_name = event['user_name']
        await self.send(text_data=json.dumps({
            'message': f'{user_name}: {message}'
        }))
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
        await self.send(text_data=json.dumps({
            'message': 'Disconnected from group chat room√!'
        }))

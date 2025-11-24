from django.urls import path, include
from .views import main
from .views import post_detail, delete_post, redact_post
from .views import post1
from .views import post2
from .views import post3
from .views import post4
from .views import rules
from .views import post
from .views import create_post, create_chat, show_chat, my_chats
from .views import register
from .views import profile
from .views import test_websocket
urlpatterns = [
    path('post/1', post1),
    path('post/2', post2),
    path('post/3', post3),
    path('post/4', post4),

    path('auth/', include('django.contrib.auth.urls')),

    path('auth/register', register, name='register'),

    path('', main, name='main'),
    path('rules', rules),
    path('post/create/', create_post),

    path('chat/create/', create_chat, name='create_chat'),

    path('chat/<int:chat_id>/', test_websocket, name='show_chat'),

    path('post/<int:pk>/', post_detail, name='post_detail'),

    path('post/delete', delete_post, name='post_detele'),

    path('post/redact', redact_post, name='redact_post'),

    path('profile/<int:id>/', profile, name='profile'),

    path('chat/my-chats/', my_chats, name='my_chats'),

    path('post/', post),


]

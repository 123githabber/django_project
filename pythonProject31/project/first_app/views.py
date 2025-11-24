from gc import get_objects
from django.contrib import messages
# Create your views here.
from django.shortcuts import render,redirect
from .models import Post, UserImpl, Chat, Message
from django.shortcuts import get_object_or_404
from .forms import PostForm, RegistrationForm
from django.views import View
from django.contrib.auth import logout
from django.contrib.auth import login, authenticate
from django import forms
from django.contrib.auth.models import User
from django.urls import reverse
from django.db.models import Q
from django.core.exceptions import PermissionDenied
from django.contrib.auth import get_user_model
from django.core  import serializers
User = get_user_model()

def main(request):
    items = Post.objects.all().order_by('-created_at')
    context = {'items': items}
    return render(request, 'main.html',context)


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    owner = UserImpl.objects.get(id=post.user_id_id)
    context = {'post': post, 'owner': owner}
    request.session['chat_with'] = owner.id
    request.session['post_id'] = post.id
    return render(request, 'generic_post.html', context)


def profile(request, id):
    profile = get_object_or_404(UserImpl, pk=id)
    items = Post.objects.filter(user_id_id=id).order_by('-created_at')
    context = {'profile': profile, 'items': items}
    request.session['id'] = profile.id
    return render(request,'profile.html', context)

def post(request):
    return render(request, 'post-main.html')

def create_post(request):
    form = PostForm()
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        price = request.POST['price']
        user_id = User.objects.get(id = request.user.id).id
        image_path = request.POST['image_path']
        Post.objects.create(title=title, description=description, price=price, user_id_id=user_id, image_path=image_path)
        return redirect(reverse('main'))
    return render(request, 'create_post.html', {'form': form})


def create_chat(request):
    if request.method == 'POST' and request.user.is_authenticated:
        user_id_id = request.user.id
        chat_with = request.session.get('chat_with')
        if (not Chat.objects.filter(user_id_id=user_id_id, chat_with=chat_with).exists()) and (not Chat.objects.filter(user_id_id=chat_with, chat_with=user_id_id).exists()):

            Chat.objects.create(user_id_id=user_id_id, chat_with=chat_with)
        try:
            context = Chat.objects.get(user_id_id=user_id_id,chat_with=chat_with)
        except Chat.DoesNotExist:
            context = Chat.objects.get(user_id_id=chat_with, chat_with=user_id_id)
        chat_id = context.id
        return redirect(reverse('show_chat', args=[chat_id]))


def show_chat(request, chat_id):
    chat = get_object_or_404(Chat, pk=chat_id)
    if request.user.id == chat.user_id_id or request.user.id == chat.chat_with:
        return render(request,'chat.html')
    else:
        raise PermissionDenied("У вас нет доступа к этой странице")


def my_chats(request):
    chats = Chat.objects.filter( Q(user_id_id=request.user.id) | Q(chat_with = request.user.id)).order_by('-created_at')
    context = {'chats': chats}
    return render(request,'my_chats.html',context)


def register(request):
    if request.user.is_authenticated:
        messages.info(request, 'Вы уже авторизованы!')
        return redirect('/app/')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            email = form.cleaned_data['email']
            phone = form.cleaned_data['phone']
            if UserImpl.objects.filter(username=username).exists():
                raise forms.ValidationError("Username already exists!")
            user = UserImpl.objects.create_user(username=username, password=password, email=email, phone=phone)
            if user is not None:
                login(request, user)
            messages.success(request, f'Аккаунт создан для {username}! Добро пожаловать!')
            return redirect('/app/')
        # else:
        #     return redirect('/app/')
    else:
        form = RegistrationForm()
    return render(request,"registration/register.html",{"form":form})



def post1(request):
    return render(request, 'post1.html')
def post2(request):
    return render(request, 'post2.html')
def post3(request):
    return render(request, 'post3.html')
def post4(request):
    return render(request, 'post4.html')
def rules(request):
    return render(request, 'rules.html')


def test_websocket(request, chat_id):
    chat = get_object_or_404(Chat, pk=chat_id)
    messages = Message.objects.filter(chat_id_id=chat_id).select_related('user_id').order_by('created_at')
    context = {'chat': chat, 'messages': messages}
    return render(request,'chat/text_websocket.html', context)


def delete_post(request):
    if request.method == 'POST':
        post_id = request.session.get('post_id')
        Post.objects.filter(id=post_id).delete()
        return redirect('/app/')


def redact_post(request):
    post = Post.objects.get(id=request.session.get('post_id'))

    if post.user_id_id != request.user.id:
        return redirect('/app/')
    initial_data = {'title': post.title, 'description': post.description, 'price': post.price,
                    'image_path': post.image_path}
    post_form = PostForm(initial=initial_data)
    if request.method == 'POST':
        post_form = PostForm(request.POST)
        if post_form.is_valid():
            Post.objects.filter(id=request.session.get('post_id')).update(title=post_form.cleaned_data['title'],description=post_form.cleaned_data['description'],price=post_form.cleaned_data['price'],image_path=post_form.cleaned_data['image_path'])
            return render(request,'redact_post.html', {'post_form': post_form})

    return render(request, 'redact_post.html', {'post_form': post_form})

















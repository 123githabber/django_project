from django.db import models

# Create your models here.

class Model(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name




class UserImpl(models.Model):
    username = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=50)
    password_hash = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    image_path = models.ImageField(upload_to='img/', default='https://www.shutterstock.com/image-vector/avatar-gender-neutral-silhouette-vector-600nw-2470054311.jpg', max_length=200)

class Post(models.Model):
    user_id = models.ForeignKey('UserImpl', on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    image_path = models.ImageField(upload_to='img/', default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQc1voefNh4fs2g06jlFn7gm3DGNklHqrd_CQ&s', max_length=200)


class Chat(models.Model):
    user_id = models.ForeignKey('UserImpl', on_delete = models.CASCADE)
    chat_with = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class Message(models.Model):
    chat_id = models.ForeignKey('Chat', on_delete = models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    message = models.TextField()
    user_id = models.ForeignKey('UserImpl', on_delete = models.CASCADE)











from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class PostForm(forms.Form):
    title = forms.CharField()
    description = forms.CharField()
    price = forms.DecimalField(max_digits=10, decimal_places=2)
    image_path = forms.URLField()

class RegistrationForm(forms.Form):
    username = forms.CharField(required=True, help_text='Required. 30 characters max.', label='Username')
    password = forms.CharField(label='Password', widget=forms.PasswordInput)
    email = forms.EmailField( required=True, help_text='Required. Inform a valid email address.', label='Email')
    phone = forms.CharField( required=True, help_text='Required. Inform a valid phone number.', label='Phone number')

    # def clean_username(self):
    #     username = self.cleaned_data['username']
    #     if User.objects.filter(username=username).exists():
    #         raise forms.ValidationError("Username already exists!")
    #     return username


    # class Meta:
    #     model = User
    #     fields = ('username', 'email', 'password')

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
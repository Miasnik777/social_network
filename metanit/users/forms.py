from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser,Message

class SignUpForm(UserCreationForm):  
    class Meta:      
        model = CustomUser       
        fields = ('username', 'email', 'password1', 'password2')

class LoginForm(AuthenticationForm): 
    pass
class SendMessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['recipient', 'subject', 'body']
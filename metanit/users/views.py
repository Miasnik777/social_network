from django.shortcuts import render, redirect 
from django.urls import reverse_lazy 
from django.views.generic.edit import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from .forms import SignUpForm, LoginForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

class RegisterView(CreateView):  
    form_class = SignUpForm   
    success_url = reverse_lazy('login') 
    template_name = 'register.html'

class Login(LoginView):  
    authentication_form = LoginForm 
    template_name = 'login.html' 
    next_page = '/'

def home(request):
    return HttpResponse("Welcome to our website!")
class Logout(LogoutView):  
    next_page = '/'
@login_required
def send_message(request):
    if request.method == 'POST':
        form = SendMessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            return redirect('inbox')
    else:
        form = SendMessageForm()
    return render(request, 'send_message.html', {'form': form})
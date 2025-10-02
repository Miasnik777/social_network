from django.contrib import admin
from django.urls import include, path
from metanit.views import send_message
from .views import send_message
urlpatterns = [    
    path('admin/', admin.site.urls), 
    path('', include('users.urls')),
    path('send-message/', send_message, name='send_message'),
    ]

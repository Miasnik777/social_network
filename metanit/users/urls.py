from django.urls import path
from .views import RegisterView, Login, Logout, home

urlpatterns = [   
    path('', home, name='home'), 
    path('register/', RegisterView.as_view(), name='register'), 
    path('login/', Login.as_view(), name='login'),  
    path('logout/', Logout.as_view(), name='logout'),
    ]#### Включаем URLs в корневой файл urls.py:

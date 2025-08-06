from django.urls import path
from .views import home, about, register_view, logout_view

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('register/', register_view, name='register'),  
    path('logout/', logout_view, name='logout'),  
    path('logout/', logout_view,name='logout'),
]
from django.urls import path, include
from django.conf import settings
from . import views

app_name = 'blist'
urlpatterns = [
    path('save_recipe/', views.save_recipe,name='save_recipe'),
]

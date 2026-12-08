from django.urls import path,include
from . import views

app_name = 'coo_recom'
urlpatterns = [
    path('blist/', views.blist,name='blist'),
    path('bwrite/', views.bwrite,name='bwrite'),
]

from django.urls import path,include
from . import views

app_name='board'
urlpatterns = [
    path('blist/', views.blist,name='blist'), # 주소에 blist가 붙으면, views파일의 blist함수를 실행하라
    path('blist2/', views.blist2,name='blist2'), # 주소에 blist2가 붙으면, views파일의 blist2함수를 실행하라
]

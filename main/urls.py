from django.urls import path
from . import views

urlpatterns = [
    path('', views.loginverification, name='loginverification'),
    

    path('colleges/', views.colleges, name='colleges'),
    path('students/', views.students, name='students'),
    path('welcome/', views.welcome, name='welcome'),

]
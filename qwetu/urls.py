from django.urls import path
from qwetu import views

urlpatterns = [
    path('', views.home, name='home'),
    path('patients/', views.patients_list, name= 'patients'),
    path('doctors/', views.home, name = 'doctors'),
    path('login', views.user_login, name = 'login'),
    path('logout/', views.user_logout, name = 'logout'),
]

from . import views
from django.urls import path 
urlpatterns = [
    path('', views.hello, name='hello'),
    path('add', views.add, name='add'),
    path('emp',views.emp_list,name='emp_list'),
    path('registration', views.registration, name='registration'),
    path('login',views.login,name='login'),
    path('logout',views.logout,name='logout')
]

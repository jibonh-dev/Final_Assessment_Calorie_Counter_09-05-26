
from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('', register_page, name='register_page'),
    path('Home/', Home, name='Home'),
    path('login_page/', login_page, name='login_page'),
    path('logout_page/', logout_page, name='logout_page'),

    path('profile_update/', profile_update, name='profile_update'),

    path('daily_calories/', daily_calories, name='daily_calories'),
    path('add_calorie/', add_calorie, name='add_calorie'),
    path('update_calorie/<int:id>/', update_calorie, name='update_calorie'),
    path('delete_calorie/<int:id>/', delete_calorie, name='delete_calorie'),
    
    path('dashboard/', dashboard, name='dashboard'),
]
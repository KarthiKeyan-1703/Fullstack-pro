# core/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('mood-selection/', views.mood_selection_view, name='mood_selection'),
    path('get-songs/', views.get_songs_by_mood, name='get_songs_by_mood'),
]
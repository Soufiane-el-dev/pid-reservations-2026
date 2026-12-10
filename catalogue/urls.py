
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.artist_create, name='artist_create'),
    path('<int:artist_id>/', views.show, name='show'),
]

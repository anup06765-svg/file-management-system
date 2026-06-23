from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('restore/', views.restore, name='restore'),
    path('dark-mode/',views.toggle_dark_mode,name='dark_mode'),
]
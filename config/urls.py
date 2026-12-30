from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_page, name='home'),
    path('login/', views.login_page, name='login'),
    path('assessment/', views.assessment_page, name='assessment'),
    path('game/', views.game_page, name='game'),
]

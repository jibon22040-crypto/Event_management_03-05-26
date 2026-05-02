from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('events/', views.events_view, name='events'),
    path('events/update/<int:pk>/', views.event_update_view, name='event_update'),
    path('events/delete/<int:pk>/', views.event_delete_view, name='event_delete'),
    path('categories/', views.categories_view, name='categories'),
    path('categories/update/<int:pk>/', views.category_update_view, name='category_update'),
    path('categories/delete/<int:pk>/', views.category_delete_view, name='category_delete'),
    path('profile/', views.profile_view, name='profile'),
    path('change-password/', views.change_password_view, name='change_password'),
]
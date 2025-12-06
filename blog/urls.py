from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('create/', views.post_create, name='post_create'),
    path('edit/<slug:slug>/', views.post_edit, name='post_edit'),
    path('delete/<slug:slug>/', views.post_delete, name='post_delete'),

    path('category/add/', views.category_create, name='category_create'),
    path('category/delete/<int:id>/', views.category_delete, name='category_delete'),

    path('comment/approve/<int:id>/', views.approve_comment, name='approve_comment'),
    path('comment/delete/<int:id>/', views.delete_comment, name='delete_comment'),
]


from django.urls import path
from . import views
# http://127.0.0.1:8000/blogs/
# http://127.0.0.1:8000/blogs/5/
urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('<int:pk>/', views.blog_detail, name='blog_detail'),
    path('create/', views.blog_create, name='blog_create'),
    path('<int:pk>/update/', views.blog_update, name='blog_update'),
    path('<int:pk>/delete/', views.blog_delete, name='blog_delete'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),
    path('myblogs/', views.my_blogs, name='my_blogs'),
    path('home/', views.home, name='home'),

]

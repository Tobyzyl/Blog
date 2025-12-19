from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import PostUpdateView

urlpatterns = [
    # 主页
    path('', views.home, name='home'),
    
    # 用户认证
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='blogs/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    
    # 博客文章操作
    path('new/', views.new_post, name='new_post'),
    path('post/<int:pk>/edit/', PostUpdateView.as_view(), name='edit_post'),
]
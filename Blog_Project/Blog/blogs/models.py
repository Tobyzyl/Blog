from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse

class BlogPost(models.Model):
    title = models.CharField(max_length=200, verbose_name="标题")
    text = models.TextField(verbose_name="内容")
    date_added = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    # 19-5新增：关联用户
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        verbose_name="作者",
        related_name='blog_posts'
    )
    
    class Meta:
        ordering = ['-date_added']  # 按时间倒序排列
        verbose_name = "博客文章"
        verbose_name_plural = "博客文章"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('home')
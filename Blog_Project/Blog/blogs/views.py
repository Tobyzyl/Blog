from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import BlogPost
from .forms import BlogPostForm
from django.db.models import Q

def home(request):
    """主页：显示所有博客文章"""
    posts = BlogPost.objects.all().order_by('-date_added')
    context = {'posts': posts}
    return render(request, 'blogs/home.html', context)

@login_required
def new_post(request):
    """创建新文章"""
    if request.method != 'POST':
        form = BlogPostForm()
    else:
        form = BlogPostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.owner = request.user
            new_post.save()
            messages.success(request, '文章创建成功！')
            return redirect('home')
    context = {'form': form}
    return render(request, 'blogs/new_post.html', context)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """编辑文章视图"""
    model = BlogPost
    form_class = BlogPostForm
    template_name = 'blogs/edit_post.html'
    success_url = reverse_lazy('home')
    
    def test_func(self):
        """检查用户是否有权限编辑"""
        post = self.get_object()
        return self.request.user == post.owner
    
    def handle_no_permission(self):
        """无权限时的处理"""
        messages.error(self.request, '您没有权限编辑此文章！')
        return redirect('home')
    
    def form_valid(self, form):
        """表单验证通过"""
        messages.success(self.request, '文章更新成功！')
        return super().form_valid(form)

def register(request):
    """用户注册视图"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '注册成功！')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'blogs/register.html', {'form': form})
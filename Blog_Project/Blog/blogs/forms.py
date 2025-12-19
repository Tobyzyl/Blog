from django import forms
from .models import BlogPost
from django.contrib.auth.models import User

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入标题'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': '请输入内容'}),
        }
        labels = {
            'title': '标题',
            'text': '内容',
        }
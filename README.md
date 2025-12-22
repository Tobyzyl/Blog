# Blog

项目概述

  这是一个基于Django框架开发的博客系统，实现了完整的博客文章管理功能，包括用户认证、文章创建、编辑、浏览以及权限控制等功能。

系统功能

  1、用户注册、登录和退出

  2、公开浏览所有博客文章

  3、注册用户可创建新文章

  4、用户只能编辑自己创建的文章

  5、管理员后台管理所有用户和文章

  6、响应式界面设计

如何运行

  1、在命令行中进入包含manage.py文件的目录：
  
  cd Blog_Project\Blog

  2、确保已安装Django，如未安装请执行：
  
  pip install django

  3、执行以下命令创建数据库和超级用户：
  
    python manage.py makemigrations
    
    python manage.py migrate
    
    python manage.py createsuperuser

  4、启动开发服务器：python manage.py runserver

博客首页：http://127.0.0.1:8000/

管理员后台：http://127.0.0.1:8000/admin/


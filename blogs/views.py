from django.shortcuts import render,redirect,get_object_or_404
from . import models
from .models import Blog,Category,Comment,Property
from django.db.models import Q
from django.http import HttpResponseRedirect

# Create your views here.


def posts_by_category(request,category_id):
    posts=Blog.objects.filter(status=1,category=category_id).order_by('-created_at')
    try:
        category=Category.objects.get(pk=category_id)
    except:
        return redirect('home')
    context = {
        'posts' : posts,
        'category' : category ,
    }
    return render(request,'posts_by_category.html',context)

def blogs(request,slug):
    single_blog=get_object_or_404(Blog,slug=slug,status=1)
    if request.method=='POST':
        comment=Comment()
        comment.user=request.user
        comment.blog=single_blog
        comment.comment=request.POST['comment']
        comment.save()
        return HttpResponseRedirect(request.path_info)
    comments=Comment.objects.filter(blog=single_blog)
    context={
        'single_blog' : single_blog ,
        'comments' : comments ,
    }
    return render(request,'blogs.html',context)

def search(request):
    keyword=request.GET.get('keyword')
    blogs=Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword))
    properties=Property.objects.filter(Q(title__icontains=keyword) | Q(location__icontains=keyword))
    context={
        'blogs' : blogs ,
        'properties' : properties ,
    }
    return render(request,'search.html',context)



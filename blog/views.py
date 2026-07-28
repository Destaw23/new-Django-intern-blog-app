from django.shortcuts import render, redirect, get_object_or_404
from .models import Blog
from .forms import BlogForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm
# Create your views here.
def blog_list(request):
    blogs = Blog.objects.filter(isPublished=True).order_by('created_at')
   
    return render(request, 'blog/list.html', {'blogs': blogs , 'page_title': 'All Blogs'})

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk, isPublished=True)
    blog.number_of_views += 1
    blog.save()
    return render(request, 'blog/detail.html', {'blog': blog})
       #  MY BLOG view
@login_required
def my_blogs(request):
    blogs = Blog.objects.filter(author=request.user).order_by('created_at')
    return render(request, 'blog/list.html', {
        'blogs': blogs , 'page_title': 'My Blogs'
    })

        ##   CREATE  views
@login_required
def blog_create(request):
    if request.method == 'POST':
        form = BlogForm(request.POST)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            return redirect('blog_list')
    else:
        form = BlogForm()
    return render(request, 'blog/form.html', {
        'form': form
    })

        ##  UPDATE  views
@login_required
def blog_update(request, pk):
    blog = get_object_or_404(
        Blog,
        pk=pk,
        author=request.user
    )
    if request.method == "POST":
        form = BlogForm(
            request.POST,
            instance=blog
        )
        if form.is_valid():
            form.save()
            return redirect(
                'blog_detail',
                pk=pk
            )
    else:
        form = BlogForm(instance=blog)
    return render(
        request,
        'blog/form.html',
        {'form': form}
    )
       ##  DELETE  views
@login_required
def blog_delete(request, pk):
    blog = get_object_or_404(
        Blog,
        pk=pk,
        author=request.user
    )
    if request.method == "POST":
        blog.delete()
        return redirect('blog_list')
    return render(
        request,
        'blog/confirm_delete.html',
        {'blog': blog}
    )

      #REGISTRATION views
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('blog_list')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {
        'form': form
    })
      # LOGIN  views
def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        print(request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('blog_list')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {
        'form': form
    })
       #logout views
def user_logout(request):
    logout(request)
    #request.session.flush()
    return redirect('user_login')


def home(request):
    #print(dict(request.session.items()))
    return render(request,"home.html",{
         "session_id":request.session.session_key
         #"dict":dict(request.session.items())
   })
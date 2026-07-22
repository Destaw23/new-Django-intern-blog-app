from django.shortcuts import render, redirect, get_object_or_404

from .models import Blog
from .forms import BlogForm
# Create your views here.
def blog_list(request):
    blogs = Blog.objects.filter(isPublished=True).order_by('created_at')
    return render(request, 'blog/list.html', {'blogs': blogs})

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk, isPublished=True)
    blog.number_of_views += 1
    blog.save()
    return render(request, 'blog/detail.html', {'blog': blog})

##########################   CREATE  ###########################


def blog_create(request):

    if request.method == 'POST':

        form = BlogForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('blog_list')

    else:

        form = BlogForm()

    return render(request, 'blog/form.html', {'form': form})

#########################  UPDATE  ############################

def blog_update(request, pk):

    blog = get_object_or_404(Blog, pk=pk)

    if request.method == 'POST':

        form = BlogForm(request.POST, instance=blog)

        if form.is_valid():

            form.save()

            return redirect('blog_detail', pk=pk)

    else:

        form = BlogForm(instance=blog)

    return render(request, 'blog/form.html', {'form': form})

######################  DELETE  ###############################

def blog_delete(request, pk):

    blog = get_object_or_404(Blog, pk=pk)

    if request.method == "POST":

        blog.delete()

        return redirect('blog_list')

    return render(request, 'blog/confirm_delete.html', {'blog': blog})
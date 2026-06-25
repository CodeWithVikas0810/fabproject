from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Post
from .forms import PostForm

# Create your views here.


@login_required
def feed(request):

    posts = Post.objects.select_related("user").order_by("-created_at")

    form = PostForm()

    return render(request, "posts/feed.html", {"posts": posts, "form": form})


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST,request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
    return redirect("posts:feed")


@login_required
def edit_post(request, id):
    post = get_object_or_404(Post, id=id, user=request.user)

    if request.method == "POST":
        form = PostForm(request.POST,request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect("posts:feed")
    else:
        form = PostForm(instance=post)
    return render(request, "posts/edit_post.html", {"form": form})


@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, user=request.user)
    if request.method == "POST":
        post.delete()
        return redirect("posts:feed")
    return render(request, "posts/delete_post.html", {"post": post})


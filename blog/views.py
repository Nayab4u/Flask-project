from django.shortcuts import render, get_object_or_404, redirect
from .models import Post, Category, Comment
from .forms import PostForm, CategoryForm, CommentForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required


def home(request):
    posts = Post.objects.all().order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'blog/home.html', {
        'posts': posts,
        'categories': categories
    })


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.filter(approved=True)

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.post = post
                comment.user = request.user
                comment.save()
                messages.success(request, 'Comment submitted for approval.')
                return redirect('post_detail', slug=slug)
        else:
            messages.error(request, "Login required.")

    else:
        form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created.')
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'blog/home.html', {'form': form})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.user != post.author and not request.user.is_staff:
        messages.error(request, 'Not allowed.')
        return redirect('home')

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated.')
            return redirect('post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)

    return render(request, 'blog/home.html', {'form': form, 'post': post})


@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.user != post.author and not request.user.is_staff:
        messages.error(request, 'Not allowed.')
        return redirect('home')

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted.')
        return redirect('home')

    return render(request, 'blog/post_detail.html', {'post': post})


# ---------------- CATEGORY ----------------

@staff_member_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category added.')
            return redirect('home')
    else:
        form = CategoryForm()

    return render(request, 'blog/home.html', {'form': form})


@staff_member_required
def category_delete(request, id):
    cat = get_object_or_404(Category, id=id)
    cat.delete()
    messages.success(request, 'Category deleted.')
    return redirect('home')


# ---------------- COMMENT APPROVAL ----------------

@staff_member_required
def approve_comment(request, id):
    comment = get_object_or_404(Comment, id=id)
    comment.approved = True
    comment.save()
    messages.success(request, 'Comment approved.')
    return redirect('post_detail', slug=comment.post.slug)


@staff_member_required
def delete_comment(request, id):
    comment = get_object_or_404(Comment, id=id)
    slug = comment.post.slug
    comment.delete()
    messages.success(request, 'Comment removed.')
    return redirect('post_detail', slug=slug)

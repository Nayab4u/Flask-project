from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User  # Add this import
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Assign permissions based on user type (simplified)
            # In a real app, you'd use groups or more sophisticated permission system
            if User.objects.count() == 1:  # First user is admin
                user.is_staff = True
                user.is_superuser = True
                user.save()
            
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Advanced Blog.')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    user_posts = request.user.posts.all() if hasattr(request.user, 'posts') else []
    user_comments = request.user.comments.all() if hasattr(request.user, 'comments') else []
    
    context = {
        'user_posts': user_posts,
        'user_comments': user_comments,
    }
    return render(request, 'accounts/profile.html', context)

def custom_logout(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been successfully logged out.')
        return redirect('home')
    return render(request, 'accounts/logout_confirm.html')
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model

User = get_user_model()

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('catalog:shop')
        messages.error(request, 'Invalid username or password')
    return render(request, 'accounts/login.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        mobile_number = request.POST.get('mobile_number')
        gender = request.POST.get('gender')
        address = request.POST.get('address')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'accounts/register.html')

        if User.objects.filter(username=username).exists() or User.objects.filter(email=email).exists():
            messages.error(request, 'User already exists with this username or email')
            return render(request, 'accounts/register.html')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
        )
        user.mobile_number = mobile_number
        user.gender = gender
        user.address = address
        user.save()
        messages.success(request, 'Successfully registered. Please login.')
        return redirect('accounts:login')

    return render(request, 'accounts/register.html')


def forgot_password_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if new_password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return render(request, 'accounts/forgot_password.html')

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            messages.error(request, 'Invalid user')
            return render(request, 'accounts/forgot_password.html')

        user.set_password(new_password)
        user.save()
        messages.success(request, 'Password updated. Please login.')
        return redirect('accounts:login')

    return render(request, 'accounts/forgot_password.html')


@login_required
def profile_view(request):
    orders = request.user.orders.prefetch_related('items', 'items__product').order_by('-created_at')
    return render(request, 'accounts/profile.html', {"orders": orders})


def logout_view(request):
    logout(request)
    return redirect('accounts:login')

# Create your views here.

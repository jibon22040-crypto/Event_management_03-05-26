from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import EventModel, CategoryModel
from .forms import EventForm, UserRegistrationForm, LoginForm, ChangePasswordForm


def home_view(request):
    if request.user.is_authenticated:
        return redirect('events')
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Registration successful. Please login.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('events')
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def events_view(request):
    if request.user.user_type == 'Admin':
        events = EventModel.objects.all()
        form = None
    else:
        events = EventModel.objects.filter(created_by=request.user)
        if request.method == 'POST':
            form = EventForm(request.POST)
            if form.is_valid():
                event = form.save(commit=False)
                event.created_by = request.user
                event.save()
                messages.success(request, 'Event created successfully.')
                return redirect('events')
        else:
            form = EventForm()

    return render(request, 'events.html', {'events': events, 'form': form})


@login_required
def event_update_view(request, pk):
    event = get_object_or_404(EventModel, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully.')
            return redirect('events')
    else:
        form = EventForm(instance=event)
    return render(request, 'event_form.html', {'form': form})


@login_required
def event_delete_view(request, pk):
    event = get_object_or_404(EventModel, pk=pk, created_by=request.user)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully.')
        return redirect('events')
    return render(request, 'event_confirm_delete.html', {'event': event})


@login_required
def categories_view(request):
    if request.user.user_type != 'Admin':
        messages.error(request, 'Only admins can manage categories.')
        return redirect('events')

    if request.method == 'POST':
        category_name = request.POST.get('category_name', '').strip()
        if category_name:
            CategoryModel.objects.get_or_create(category_name=category_name)
            messages.success(request, 'Category saved successfully.')
            return redirect('categories')
        messages.error(request, 'Category name is required.')

    categories = CategoryModel.objects.all()
    return render(request, 'categories.html', {'categories': categories})


@login_required
def category_update_view(request, pk):
    if request.user.user_type != 'Admin':
        messages.error(request, 'Only admins can manage categories.')
        return redirect('events')

    category = get_object_or_404(CategoryModel, pk=pk)
    if request.method == 'POST':
        category_name = request.POST.get('category_name', '').strip()
        if category_name:
            category.category_name = category_name
            category.save()
            messages.success(request, 'Category updated successfully.')
            return redirect('categories')
        messages.error(request, 'Category name is required.')

    return render(request, 'category_form.html', {'category': category})


@login_required
def category_delete_view(request, pk):
    if request.user.user_type != 'Admin':
        messages.error(request, 'Only admins can manage categories.')
        return redirect('events')

    category = get_object_or_404(CategoryModel, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully.')
        return redirect('categories')
    return render(request, 'category_confirm_delete.html', {'category': category})


@login_required
def profile_view(request):
    return render(request, 'profile.html', {'user': request.user})


@login_required
def change_password_view(request):
    if request.method == 'POST':
        form = ChangePasswordForm(request.POST)
        if form.is_valid():
            old_password = form.cleaned_data['old_password']
            new_password = form.cleaned_data['new_password']
            if request.user.check_password(old_password):
                request.user.set_password(new_password)
                request.user.save()
                messages.success(request, 'Password changed successfully.')
                return redirect('login')
            messages.error(request, 'Old password is incorrect.')
    else:
        form = ChangePasswordForm()
    return render(request, 'change_password.html', {'form': form})

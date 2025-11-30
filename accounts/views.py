from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from django.core.cache import cache
from .forms import SignUpForm, ProfileForm, UserUpdateForm
from .models import profile
from django.contrib.auth.decorators import login_required

# ==========================
# Signup
# ==========================
def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data['username']
            password = form.cleaned_data['password1']
            user = authenticate(username=username, password=password)
            login(request, user)
            return render(request, 'accounts/profile.html')  # تأكد من المسار
    else: 
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

# ==========================
# Profile View مع Caching
# ==========================
@login_required
def profile_view(request):
    cache_key = f"profile_{request.user.id}"
    profile_instance = cache.get(cache_key)

    if not profile_instance:
        profile_instance = profile.objects.get(user=request.user)
        cache.set(cache_key, profile_instance, 300)  # 5 دقائق

    return render(request, 'accounts/profile.html', {'profile': profile_instance})

# ==========================
# Edit Profile
# ==========================
@login_required
def edit_profile(request):
    profile_instance = get_object_or_404(profile, user=request.user)
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileForm(request.POST, request.FILES, instance=profile_instance)
        if profile_form.is_valid() and user_form.is_valid():
            profile_form.save()
            user_form.save()
            # مسح الكاش بعد التحديث
            cache_key = f"profile_{request.user.id}"
            cache.delete(cache_key)
            return redirect('profile')
    else:
        profile_form = ProfileForm(instance=profile_instance)
        user_form = UserUpdateForm(instance=request.user)
    return render(request, 'accounts/edit_profile.html', {'form': profile_form, 'user': user_form})

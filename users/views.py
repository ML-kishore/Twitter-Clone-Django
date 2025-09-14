from django.shortcuts import render,redirect
from django.http import request
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,authenticate,logout
from .models import Profile
from django.contrib import messages
from twitter_app.models import Tweets
from .forms import UserRegistrationForm,AuthenticationForm,UserLoginForm,Profileform,UserUpdateForm

# Create your views here.

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            form.save()
            return redirect('tweets-home')
            
    else:
        form = UserRegistrationForm()
    return render(request,'users/register.html',{'form':form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request,data = request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request,username=username,password=password)
            if user is not None:
                login(request,user)
            return redirect('tweets-home')
    else:
        form = UserLoginForm()
    return render(request,'users/login.html',{'form':form})


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return render(request,'users/logout.html')

@login_required
def profile(request):
    try:
        profile = request.user.profile
    except:
        # Create if not exists
        profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = Profileform(request.POST, request.FILES, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your account has been updated!')
            return redirect('create_profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = Profileform(instance=profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'users/profile.html', context)



        



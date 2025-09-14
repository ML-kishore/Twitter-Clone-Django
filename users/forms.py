
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from .models import Profile

class UserRegistrationForm(UserCreationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter username'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class':'form-control','placeholder':'Enter email'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter Password'})
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter Password2'})
    )
    class Meta:
        model = User
        fields = ['username','email','password1','password2']


class UserLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Enter username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'Enter Password'})
    )
    class Meta:
        model = User
        fields = ['username','passsword']

class Profileform(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image']

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(max_length=200)
    class Meta:
        model = User
        fields = ['username','email']

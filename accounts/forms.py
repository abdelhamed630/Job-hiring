from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import profile

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        
        def __str__ (self):
            return self.username
        
        
class ProfileForm(forms.ModelForm):
    class Meta:
        model = profile
        fields = ('bio', 'city', 'birth_date', 'profile_picture','phone')
        
        
class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name','last_name')
    
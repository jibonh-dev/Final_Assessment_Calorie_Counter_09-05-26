from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import ProfileModel,ConsumedCaloryModel


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = '__all__'
        fields = ['username', 'email', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    pass


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = '__all__'
        exclude = ['user', 'bmr']
        widgets = {
            'weight(kg)': forms.NumberInput(attrs={'step': '0.01'}),
            'height(cm)': forms.NumberInput(attrs={'step': '0.01'}),
        }
        
        

class ConsumedCalorieForm(forms.ModelForm):
    class Meta:
        model = ConsumedCaloryModel
        fields = '__all__'
        exclude = ['user', 'date']
        widgets = {
            'calory': forms.NumberInput(attrs={'step': '0.01'}),
        }  
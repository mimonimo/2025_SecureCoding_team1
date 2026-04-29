from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(label='ID', max_length=150)
    password = forms.CharField(label='Password', widget=forms.PasswordInput)
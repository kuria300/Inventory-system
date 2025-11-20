from django import forms
from django.forms import ModelForm
from django.contrib.auth.models import User
from .models import registarModel
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm

class Productform(forms.Form):
    name= forms.CharField(max_length=100, required=True, widget=forms.TextInput(attrs={'placeholder':'Enter Name', 'class':'product-name'}))
    sku= forms.CharField(label='SKU', widget=forms.TextInput(attrs={'placeholder':'e.g: W1245', 'class':'product-sku'}))
    price=forms.IntegerField( widget=forms.TextInput(attrs={'placeholder':'enter price','class':'price'}))
    quantity=forms.IntegerField(min_value=5, widget=forms.TextInput(attrs={'placeholder':'quantity','class':'product-quantity'}))
    supplier=forms.CharField(required=True, widget=forms.TextInput(attrs={'placeholder':'name supplier','class':'supplier'}))

#customform form reggistsration instead i can use a built in usercreationform
class Registration(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput)
    password_confirm=forms.CharField(widget=forms.PasswordInput, label='password_confirm')
    class Meta:
        model= User
        fields=['username', 'password', 'password_confirm']
    
    def clean(self):
        cleaned_data=self().clean()
        username=cleaned_data.get('username')
        password=cleaned_data.get('password')
        password_confirm= cleaned_data.get('password_confirm')

        if not username:
            self.add_error('username','Please add username')
        if password and password_confirm and password != password_confirm:
            self.add_error('password','password do no match')

        return cleaned_data

#built in form login so use authenticationform
class loginForm(AuthenticationForm):
    class Meta:
        model= User
        fields=('username', 'password')








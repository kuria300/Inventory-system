from django.shortcuts import render, redirect
from .forms import Productform, Registration, loginForm
from .models import ProductModel, registarModel
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.views import LogoutView
from django.contrib.auth.decorators import login_required

# Create your views here.
def hoem_view(request):
    return render(request, 'home/index.html')


@login_required
def product_view(request):
    if request.method == 'POST':
        forms= Productform(request.POST)
        if forms.is_valid():
            name= forms.cleaned_data['name']
            sku= forms.cleaned_data['sku']
            price=forms.cleaned_data['price']
            quantity= forms.cleaned_data('quantity')
            supplier= forms.cleaned_data('supplier')
            new_instance= ProductModel(name=name, sku=sku, price=price, quantity=quantity, supplier=supplier)
            new_instance.save()
    else:
        forms= Productform()

    context={'forms': forms}
    return render(request, 'create/create.html', context)

def list_view(request):
    if request.method == 'POST':
        form= Registration(request.POST)
        if form.is_valid():
            username= form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=User.objects.create_user(username=username, password=password)
            user.save()
            login(request,user)
            return redirect('home/index.html')

    else:
        form=Registration()

    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        forms= loginForm(data=request.POST)
        if forms.is_valid():
            user= forms.get_user()
            login(request, user)
            next_page= request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_page)
    else:
        forms= loginForm()
    return render(request, 'accounts/login.html', {'forms': forms})

#logout classbasedview

# class CustomLogoutView(View):
#     def get(self, request):
#         logout(request)
#         return redirect('/custom-logout-success/')

class customLogout(LogoutView):
    next_page='home/index.html'

 
 




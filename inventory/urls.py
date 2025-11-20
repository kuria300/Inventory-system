from django.urls import path
from . import views

urlpatterns= [
    path('', views.hoem_view, name='home'),
    path('create/create/', views.product_view, name='create'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/register/', views.list_view, name='register'),
    path('/logout/', views.LogoutView.as_view(), name='logout')

]


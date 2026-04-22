from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.home, name='products'),
    path('products/add/', views.insertdata, name='add_product'),
    path('products/<int:id>/', views.product_detail, name='product_detail'),
    path('products/<int:id>/edit/', views.updatedata, name='edit_product'),
    path('products/<int:id>/delete/', views.deletedata, name='delete_product'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
]

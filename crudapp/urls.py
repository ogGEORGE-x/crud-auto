from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('products/', views.home, name='products'),
    path('products/add/', views.insertdata, name='add_product'),
    path('products/<int:id>/', views.product_detail, name='product_detail'),
    path('products/<int:id>/edit/', views.updatedata, name='edit_product'),
    path('products/<int:id>/delete/', views.deletedata, name='delete_product'),
    path('login/', views.login_view, name='login_page'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),
]

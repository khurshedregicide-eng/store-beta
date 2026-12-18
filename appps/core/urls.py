from django.urls import path
from .views import HealthCheckView



from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('health/', HealthCheckView.as_view(), name='health-check'),

    path('products/', views.products_page, name='products'),
    path('products/<int:product_id>/', views.product_detail_page, name='product-detail'),

    path('cart/', views.cart_page, name='cart'),

    path('login/', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('profile/', views.profile_page, name='profile'),
]

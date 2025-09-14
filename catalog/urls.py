from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.shop_view, name='shop'),
    path('product/<slug:slug>/', views.product_detail_view, name='product_detail'),
    path('like/<slug:slug>/', views.toggle_like_view, name='toggle_like'),
    path('wishlist/', views.wishlist_view, name='wishlist'),
    path('wishlist/add/<slug:slug>/', views.add_to_wishlist_view, name='add_to_wishlist'),
    path('wishlist/remove/<slug:slug>/', views.remove_from_wishlist_view, name='remove_from_wishlist'),
]



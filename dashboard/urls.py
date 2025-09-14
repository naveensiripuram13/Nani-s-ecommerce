from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('users/', views.users_list, name='users'),
    path('orders/', views.orders_list, name='orders'),
    path('items/', views.items_sold, name='items'),
    path('users/<int:user_id>/', views.user_orders, name='user_orders'),
]




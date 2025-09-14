from django.urls import path
from . import views

app_name = 'cart'

urlpatterns = [
    path('', views.view_cart, name='view'),
    path('add/<slug:slug>/', views.add_to_cart, name='add'),
    path('update/<int:item_id>/', views.update_quantity, name='update'),
    path('remove/<int:item_id>/', views.remove_item, name='remove'),
    path('clear/', views.clear_cart, name='clear'),
]




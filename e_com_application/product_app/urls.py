from django.urls import path
from .views import *
urlpatterns = [
    path('addproduct/', add_product),
    path('viewproducts/', view_all_products),
    path('delete/<int:id>',del_by_id),
    path('cart/<int:id>',add_to_cart),
    path('deletefromcart/<int:id>',delete_from_cart),
]

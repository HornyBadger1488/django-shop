
from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListView.as_view(), name='home'),

    path(
        'add/',
        views.ProductCreateView.as_view(),
        name='add_product'
    ),

    path(
        'edit/<int:product_id>/',
        views.ProductUpdateView.as_view(),
        name='edit_product'
    ),

    path(
        'delete/<int:product_id>/',
        views.ProductDeleteView.as_view(),
        name='delete_product'
    ),

    path(
        'product/<int:pk>/',
        views.ProductDetailView.as_view(),
        name='product_detail'
    ),
]

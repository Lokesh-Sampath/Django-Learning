from django.urls import path
from products import views


urlpatterns = [
     path('<int:pk>/', views.product_detail_view, name='product-detail'),
    # path('<int:pk>/',views.product_mixin_view, basemname='product_mixin'),
    path('',views.product_list_create_view),
    # path('',views.product_mixin_view),
    path('<int:pk>/update/',views.product_update_view,name='product-edit'),
    path('<int:pk>/delete/',views.product_delete_view, name='product-delete'),
]


from django.urls import path
from .views import *

urlpatterns = [
    path('', manager_home, name='manager_home'),

    path('bodytypes/', BodyTypeListView.as_view(), name='bodytype_list'),
    path('bodytypes/<int:pk>/', BodyTypeDetailView.as_view(), name='bodytype_detail'),
    path('bodytypes/create/', BodyTypeCreateView.as_view(), name='bodytype_create'),
    path('bodytypes/<int:pk>/update/', BodyTypeUpdateView.as_view(), name='bodytype_update'),
    path('bodytypes/<int:pk>/delete/', BodyTypeDeleteView.as_view(), name='bodytype_delete'),

    path('manufacturers/', ManufacturerListView.as_view(), name='manufacturer_list'),
    path('manufacturers/<int:pk>/', ManufacturerDetailView.as_view(), name='manufacturer_detail'),
    path('manufacturers/create/', ManufacturerCreateView.as_view(), name='manufacturer_create'),
    path('manufacturers/<int:pk>/update/', ManufacturerUpdateView.as_view(), name='manufacturer_update'),
    path('manufacturers/<int:pk>/delete/', ManufacturerDeleteView.as_view(), name='manufacturer_delete'),

    path('car-models/', CarModelListView.as_view(), name='car_model_list'),
    path('car-models/<int:pk>/', CarModelDetailView.as_view(), name='car_model_detail'),
    path('car-models/create/', CarModelCreateView.as_view(), name='car_model_create'),
    path('car-models/<int:pk>/update/', CarModelUpdateView.as_view(), name='car_model_update'),
    path('car-models/<int:pk>/delete/', CarModelDeleteView.as_view(), name='car_model_delete'),

    path('cars/', CarListView.as_view(), name='car_list'),
    path('cars/<int:pk>/', CarDetailView.as_view(), name='car_detail'),
    path('cars/create/', CarCreateView.as_view(), name='car_create'),
    path('cars/<int:pk>/update/', CarUpdateView.as_view(), name='car_update'),
    path('cars/<int:pk>/delete/', CarDeleteView.as_view(), name='car_delete'),

    path('customers/', CustomerListView.as_view(), name='customer_list'),
    path('customers/<int:pk>/', CustomerDetailView.as_view(), name='customer_detail'),
    path('customers/create/', CustomerCreateView.as_view(), name='customer_create'),
    path('customers/<int:pk>/update/', CustomerUpdateView.as_view(), name='customer_update'),
    path('customers/<int:pk>/delete/', CustomerDeleteView.as_view(), name='customer_delete'),

    path('sales/', SaleListView.as_view(), name='sale_list'),
    path('sales/<int:pk>/', SaleDetailView.as_view(), name='sale_detail'),
    path('sales/create/', SaleCreateView.as_view(), name='sale_create'),
    path('sales/<int:pk>/update/', SaleUpdateView.as_view(), name='sale_update'),
    path('sales/<int:pk>/delete/', SaleDeleteView.as_view(), name='sale_delete'),

    path('sale-items/', SaleItemListView.as_view(), name='sale_item_list'),
    path('sale-items/<int:pk>/', SaleItemDetailView.as_view(), name='sale_item_detail'),
    path('sale-items/create/', SaleItemCreateView.as_view(), name='sale_item_create'),
    path('sale-items/<int:pk>/update/', SaleItemUpdateView.as_view(), name='sale_item_update'),
    path('sale-items/<int:pk>/delete/', SaleItemDeleteView.as_view(), name='sale_item_delete'),

    path('reviews/', ReviewListView.as_view(), name='review_list'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review_detail'),
    path('reviews/create/', ReviewCreateView.as_view(), name='review_create'),
    path('reviews/<int:pk>/update/', ReviewUpdateView.as_view(), name='review_update'),
    path('reviews/<int:pk>/delete/', ReviewDeleteView.as_view(), name='review_delete'),

    path('service-records/', ServiceRecordListView.as_view(), name='service_record_list'),
    path('service-records/<int:pk>/', ServiceRecordDetailView.as_view(), name='service_record_detail'),
    path('service-records/create/', ServiceRecordCreateView.as_view(), name='service_record_create'),
    path('service-records/<int:pk>/update/', ServiceRecordUpdateView.as_view(), name='service_record_update'),
    path('service-records/<int:pk>/delete/', ServiceRecordDeleteView.as_view(), name='service_record_delete'),
]

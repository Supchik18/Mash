from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter(trailing_slash=False)
router.register(r'bodytypes', BodyTypeViewSet)
router.register(r'manufacturers', ManufacturerViewSet)
router.register(r'car-models', CarModelViewSet)
router.register(r'cars', CarViewSet)
router.register(r'customers', CustomerViewSet)
router.register(r'sales', SaleViewSet)
router.register(r'sale-items', SaleItemViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'service-records', ServiceRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

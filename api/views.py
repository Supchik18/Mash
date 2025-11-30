from rest_framework import viewsets
from manager.models import (
    BodyType,
    Manufacturer,
    CarModel,
    Car,
    Customer,
    Sale,
    SaleItem,
    Review,
    ServiceRecord,
)
from .serializers import (
    BodyTypeSerializer,
    ManufacturerSerializer,
    CarModelSerializer,
    CarSerializer,
    CustomerSerializer,
    SaleSerializer,
    SaleItemSerializer,
    ReviewSerializer,
    ServiceRecordSerializer,
)
from .permissions import (
    CustomBodyTypePermissions,
    CustomManufacturerPermissions,
    CustomCarPermissions,
    CustomCarModelPermissions,
    CustomCustomerPermissions,
    CustomSalePermissions,
    CustomSaleItemPermissions,
    CustomReviewPermissions,
    CustomServiceRecordPermissions,
)
from rest_framework.pagination import PageNumberPagination
from rest_framework.mixins import ListModelMixin,CreateModelMixin, UpdateModelMixin, DestroyModelMixin, RetrieveModelMixin

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class BodyTypeViewSet(ListModelMixin, viewsets.GenericViewSet):
    queryset = BodyType.objects.all()
    serializer_class = BodyTypeSerializer
    # permission_classes = [CustomBodyTypePermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(name__icontains=search_query)
        return queryset

class ManufacturerViewSet(viewsets.ModelViewSet):
    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer
    permission_classes = [CustomManufacturerPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(name__icontains=search_query)
        return queryset

class CarModelViewSet(viewsets.ModelViewSet):
    queryset = CarModel.objects.all()
    serializer_class = CarModelSerializer
    permission_classes = [CustomCarModelPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(name__icontains=search_query)
        return queryset

class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [CustomCarPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset().select_related('car_model', 'car_model__manufacturer')
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(vin__icontains=search_query) | queryset.filter(car_model__name__icontains=search_query)
        return queryset

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [CustomCustomerPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(email__icontains=search_query)
        return queryset

class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    permission_classes = [CustomSalePermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(customer__email__icontains=search_query)
        return queryset

class SaleItemViewSet(viewsets.ModelViewSet):
    queryset = SaleItem.objects.all()
    serializer_class = SaleItemSerializer
    permission_classes = [CustomSaleItemPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset().select_related('car', 'sale')
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(car__vin__icontains=search_query) | queryset.filter(car__car_model__name__icontains=search_query)
        return queryset

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [CustomReviewPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset().select_related('car_model', 'customer')
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(comment__icontains=search_query)
        return queryset


class ServiceRecordViewSet(viewsets.ModelViewSet):
    queryset = ServiceRecord.objects.all()
    serializer_class = ServiceRecordSerializer
    permission_classes = [CustomServiceRecordPermissions]
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        queryset = super().get_queryset().select_related('car')
        car_vin = self.request.query_params.get('car', None)
        if car_vin:
            queryset = queryset.filter(car__vin__icontains=car_vin)
        return queryset

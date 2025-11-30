from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.contrib.auth.decorators import permission_required
from django.utils.decorators import method_decorator
from .models import (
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
from .forms import (
    BodyTypeForm,
    ManufacturerForm,
    CarModelForm,
    CarForm,
    CustomerForm,
    SaleForm,
    SaleItemForm,
    ReviewForm,
    ServiceRecordForm,
)


@permission_required('manager')
def manager_home(request):
    return render(request, 'manager_home.html')


@method_decorator(permission_required('manager.view_bodytype'), name='dispatch')
class BodyTypeListView(ListView):
    model = BodyType
    template_name = 'bodytype/bodytype_list.html'
    context_object_name = 'bodytypes'

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        sort = self.request.GET.get('sort', 'name')
        if sort in ['name', '-name']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_bodytype'), name='dispatch')
class BodyTypeDetailView(DetailView):
    model = BodyType
    template_name = 'bodytype/bodytype_detail.html'
    context_object_name = 'bodytype'


@method_decorator(permission_required('manager.add_bodytype'), name='dispatch')
class BodyTypeCreateView(CreateView):
    model = BodyType
    form_class = BodyTypeForm
    template_name = 'bodytype/bodytype_form.html'
    success_url = reverse_lazy('bodytype_list')


@method_decorator(permission_required('manager.change_bodytype'), name='dispatch')
class BodyTypeUpdateView(UpdateView):
    model = BodyType
    form_class = BodyTypeForm
    template_name = 'bodytype/bodytype_form.html'
    success_url = reverse_lazy('bodytype_list')


@method_decorator(permission_required('manager.delete_bodytype'), name='dispatch')
class BodyTypeDeleteView(DeleteView):
    model = BodyType
    template_name = 'bodytype/bodytype_confirm_delete.html'
    success_url = reverse_lazy('bodytype_list')


@method_decorator(permission_required('manager.view_manufacturer'), name='dispatch')
class ManufacturerListView(ListView):
    model = Manufacturer
    template_name = 'manufacturer/manufacturer_list.html'
    context_object_name = 'manufacturers'

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        sort = self.request.GET.get('sort', 'name')
        if sort in ['name', '-name', 'country', '-country']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_manufacturer'), name='dispatch')
class ManufacturerDetailView(DetailView):
    model = Manufacturer
    template_name = 'manufacturer/manufacturer_detail.html'
    context_object_name = 'manufacturer'


@method_decorator(permission_required('manager.add_manufacturer'), name='dispatch')
class ManufacturerCreateView(CreateView):
    model = Manufacturer
    form_class = ManufacturerForm
    template_name = 'manufacturer/manufacturer_form.html'
    success_url = reverse_lazy('manufacturer_list')


@method_decorator(permission_required('manager.change_manufacturer'), name='dispatch')
class ManufacturerUpdateView(UpdateView):
    model = Manufacturer
    form_class = ManufacturerForm
    template_name = 'manufacturer/manufacturer_form.html'
    success_url = reverse_lazy('manufacturer_list')


@method_decorator(permission_required('manager.delete_manufacturer'), name='dispatch')
class ManufacturerDeleteView(DeleteView):
    model = Manufacturer
    template_name = 'manufacturer/manufacturer_confirm_delete.html'
    success_url = reverse_lazy('manufacturer_list')


@method_decorator(permission_required('manager.view_carmodel'), name='dispatch')
class CarModelListView(ListView):
    model = CarModel
    template_name = 'car_model/car_model_list.html'
    context_object_name = 'car_models'

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        sort = self.request.GET.get('sort', 'name')
        if sort in ['name', '-name', 'base_price', '-base_price']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_carmodel'), name='dispatch')
class CarModelDetailView(DetailView):
    model = CarModel
    template_name = 'car_model/car_model_detail.html'
    context_object_name = 'car_model'


@method_decorator(permission_required('manager.add_carmodel'), name='dispatch')
class CarModelCreateView(CreateView):
    model = CarModel
    form_class = CarModelForm
    template_name = 'car_model/car_model_form.html'
    success_url = reverse_lazy('car_model_list')


@method_decorator(permission_required('manager.change_carmodel'), name='dispatch')
class CarModelUpdateView(UpdateView):
    model = CarModel
    form_class = CarModelForm
    template_name = 'car_model/car_model_form.html'
    success_url = reverse_lazy('car_model_list')


@method_decorator(permission_required('manager.delete_carmodel'), name='dispatch')
class CarModelDeleteView(DeleteView):
    model = CarModel
    template_name = 'car_model/car_model_confirm_delete.html'
    success_url = reverse_lazy('car_model_list')


@method_decorator(permission_required('manager.view_car'), name='dispatch')
class CarListView(ListView):
    model = Car
    template_name = 'car/car_list.html'
    context_object_name = 'cars'

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(vin__icontains=search) | queryset.filter(car_model__name__icontains=search)
        sort = self.request.GET.get('sort', '-added_at')
        if sort in ['year', '-year', 'price', '-price', 'added_at', '-added_at']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_car'), name='dispatch')
class CarDetailView(DetailView):
    model = Car
    template_name = 'car/car_detail.html'
    context_object_name = 'car'


@method_decorator(permission_required('manager.add_car'), name='dispatch')
class CarCreateView(CreateView):
    model = Car
    form_class = CarForm
    template_name = 'car/car_form.html'
    success_url = reverse_lazy('car_list')


@method_decorator(permission_required('manager.change_car'), name='dispatch')
class CarUpdateView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = 'car/car_form.html'
    success_url = reverse_lazy('car_list')


@method_decorator(permission_required('manager.delete_car'), name='dispatch')
class CarDeleteView(DeleteView):
    model = Car
    template_name = 'car/car_confirm_delete.html'
    success_url = reverse_lazy('car_list')


@method_decorator(permission_required('manager.view_customer'), name='dispatch')
class CustomerListView(ListView):
    model = Customer
    template_name = 'customer/customer_list.html'
    context_object_name = 'customers'

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(email__icontains=search) | queryset.filter(first_name__icontains=search) | queryset.filter(last_name__icontains=search)
        sort = self.request.GET.get('sort', 'first_name')
        if sort in ['first_name', '-first_name', 'email', '-email']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_customer'), name='dispatch')
class CustomerDetailView(DetailView):
    model = Customer
    template_name = 'customer/customer_detail.html'
    context_object_name = 'customer'


@method_decorator(permission_required('manager.add_customer'), name='dispatch')
class CustomerCreateView(CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customer/customer_form.html'
    success_url = reverse_lazy('customer_list')


@method_decorator(permission_required('manager.change_customer'), name='dispatch')
class CustomerUpdateView(UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customer/customer_form.html'
    success_url = reverse_lazy('customer_list')


@method_decorator(permission_required('manager.delete_customer'), name='dispatch')
class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = 'customer/customer_confirm_delete.html'
    success_url = reverse_lazy('customer_list')


@method_decorator(permission_required('manager.view_sale'), name='dispatch')
class SaleListView(ListView):
    model = Sale
    template_name = 'sale/sale_list.html'
    context_object_name = 'sales'

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        sort = self.request.GET.get('sort', '-created_at')
        if sort in ['created_at', '-created_at', 'total_price', '-total_price']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_sale'), name='dispatch')
class SaleDetailView(DetailView):
    model = Sale
    template_name = 'sale/sale_detail.html'
    context_object_name = 'sale'


@method_decorator(permission_required('manager.add_sale'), name='dispatch')
class SaleCreateView(CreateView):
    model = Sale
    form_class = SaleForm
    template_name = 'sale/sale_form.html'
    success_url = reverse_lazy('sale_list')


@method_decorator(permission_required('manager.change_sale'), name='dispatch')
class SaleUpdateView(UpdateView):
    model = Sale
    form_class = SaleForm
    template_name = 'sale/sale_form.html'
    success_url = reverse_lazy('sale_list')


@method_decorator(permission_required('manager.delete_sale'), name='dispatch')
class SaleDeleteView(DeleteView):
    model = Sale
    template_name = 'sale/sale_confirm_delete.html'
    success_url = reverse_lazy('sale_list')


@method_decorator(permission_required('manager.view_saleitem'), name='dispatch')
class SaleItemListView(ListView):
    model = SaleItem
    template_name = 'sale_item/sale_item_list.html'
    context_object_name = 'sale_items'

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(car__vin__icontains=search) | queryset.filter(car__car_model__name__icontains=search)
        sort = self.request.GET.get('sort', 'price_at_sale')
        if sort in ['price_at_sale', '-price_at_sale']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_saleitem'), name='dispatch')
class SaleItemDetailView(DetailView):
    model = SaleItem
    template_name = 'sale_item/sale_item_detail.html'
    context_object_name = 'sale_item'


@method_decorator(permission_required('manager.add_saleitem'), name='dispatch')
class SaleItemCreateView(CreateView):
    model = SaleItem
    form_class = SaleItemForm
    template_name = 'sale_item/sale_item_form.html'
    success_url = reverse_lazy('sale_item_list')


@method_decorator(permission_required('manager.change_saleitem'), name='dispatch')
class SaleItemUpdateView(UpdateView):
    model = SaleItem
    form_class = SaleItemForm
    template_name = 'sale_item/sale_item_form.html'
    success_url = reverse_lazy('sale_item_list')


@method_decorator(permission_required('manager.delete_saleitem'), name='dispatch')
class SaleItemDeleteView(DeleteView):
    model = SaleItem
    template_name = 'sale_item/sale_item_confirm_delete.html'
    success_url = reverse_lazy('sale_item_list')


@method_decorator(permission_required('manager.view_review'), name='dispatch')
class ReviewListView(ListView):
    model = Review
    template_name = 'review/review_list.html'
    context_object_name = 'reviews'

    def get_queryset(self):
        queryset = super().get_queryset()
        rating = self.request.GET.get('rating')
        if rating:
            queryset = queryset.filter(rating=rating)
        sort = self.request.GET.get('sort', '-created_at')
        if sort in ['rating', '-rating', 'created_at', '-created_at']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_review'), name='dispatch')
class ReviewDetailView(DetailView):
    model = Review
    template_name = 'review/review_detail.html'
    context_object_name = 'review'


@method_decorator(permission_required('manager.add_review'), name='dispatch')
class ReviewCreateView(CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'review/review_form.html'
    success_url = reverse_lazy('review_list')


@method_decorator(permission_required('manager.change_review'), name='dispatch')
class ReviewUpdateView(UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'review/review_form.html'
    success_url = reverse_lazy('review_list')


@method_decorator(permission_required('manager.delete_review'), name='dispatch')
class ReviewDeleteView(DeleteView):
    model = Review
    template_name = 'review/review_confirm_delete.html'
    success_url = reverse_lazy('review_list')


@method_decorator(permission_required('manager.view_servicerecord'), name='dispatch')
class ServiceRecordListView(ListView):
    model = ServiceRecord
    template_name = 'service_record/service_record_list.html'
    context_object_name = 'service_records'

    def get_queryset(self):
        queryset = super().get_queryset()
        car_vin = self.request.GET.get('car')
        if car_vin:
            queryset = queryset.filter(car__vin__icontains=car_vin)
        sort = self.request.GET.get('sort', '-date')
        if sort in ['date', '-date', 'mileage', '-mileage']:
            queryset = queryset.order_by(sort)
        return queryset


@method_decorator(permission_required('manager.view_servicerecord'), name='dispatch')
class ServiceRecordDetailView(DetailView):
    model = ServiceRecord
    template_name = 'service_record/service_record_detail.html'
    context_object_name = 'service_record'


@method_decorator(permission_required('manager.add_servicerecord'), name='dispatch')
class ServiceRecordCreateView(CreateView):
    model = ServiceRecord
    form_class = ServiceRecordForm
    template_name = 'service_record/service_record_form.html'
    success_url = reverse_lazy('service_record_list')


@method_decorator(permission_required('manager.change_servicerecord'), name='dispatch')
class ServiceRecordUpdateView(UpdateView):
    model = ServiceRecord
    form_class = ServiceRecordForm
    template_name = 'service_record/service_record_form.html'
    success_url = reverse_lazy('service_record_list')


@method_decorator(permission_required('manager.delete_servicerecord'), name='dispatch')
class ServiceRecordDeleteView(DeleteView):
    model = ServiceRecord
    template_name = 'service_record/service_record_confirm_delete.html'
    success_url = reverse_lazy('service_record_list')
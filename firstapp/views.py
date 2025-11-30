from django.core.handlers.wsgi import WSGIRequest
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import *
from manager.forms import *
from django.http import JsonResponse
from manager.models import *
import json


# Create your views here.
def home(request: WSGIRequest):
    return render(request, 'home.html')

def contact(request: WSGIRequest):
    return render(request, 'contact.html')

@login_required
def catalog(request: WSGIRequest):
    cars = Car.objects.filter(status='in_stock').select_related(
        'car_model', 'car_model__manufacturer', 'car_model__body_type'
    )

    parts = Part.objects.select_related('car_model', 'car_model__manufacturer', 'car_model__body_type')

    manufacturer_id = request.GET.get("manufacturer")
    body_type_id = request.GET.get("body_type")
    price_min = request.GET.get("price_min")
    price_max = request.GET.get("price_max")
    sort_by = request.GET.get("sort")

    if manufacturer_id:
        cars = cars.filter(car_model__manufacturer_id=manufacturer_id)
        parts = parts.filter(car_model__manufacturer_id=manufacturer_id)

    if body_type_id:
        cars = cars.filter(car_model__body_type_id=body_type_id)
        parts = parts.filter(car_model__body_type_id=body_type_id)

    if price_min:
        cars = cars.filter(price__gte=price_min)
        parts = parts.filter(price__gte=price_min)

    if price_max:
        cars = cars.filter(price__lte=price_max)
        parts = parts.filter(price__lte=price_max)

    if sort_by == "price_asc":
        cars = cars.order_by("price")
        parts = parts.order_by("price")
    elif sort_by == "price_desc":
        cars = cars.order_by("-price")
        parts = parts.order_by("-price")

    manufacturers = Manufacturer.objects.all()
    body_types = BodyType.objects.all()

    return render(request, 'catalog.html', {
        'cars': cars,
        'parts': parts,
        'manufacturers': manufacturers,
        'body_types': body_types,
    })

@login_required
def part_detail(request, pk):
    part = get_object_or_404(Part, pk=pk)

    return render(request, 'includes/product_part.html', {
        'part': part
    })

@login_required
def product(request: WSGIRequest, pk: int):
    car = get_object_or_404(Car, pk=pk)

    # Создание нового отзыва
    if request.method == 'POST' and request.POST.get('action') == 'add_review':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.customer = request.user  # предполагается профиль customer
            review.car_model = car.car_model
            review.save()
            return redirect('product', pk=car.pk)
    else:
        form = ReviewForm()

    reviews = car.car_model.reviews.order_by('-created_at')

    return render(request, 'product.html', {
        'product': car,
        'form': form,
        'reviews': reviews,
    })

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user is not None:
                login(request, user)
                next_url = request.GET.get('next', '/')
                return redirect(next_url)
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect('/')
        return render(request, 'register.html', {'form': form})
    else:
        form = RegisterForm()
        return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def add_to_cart(request):
    if request.method == 'POST':
        product_type = request.POST.get('type') 
        product_id = request.POST.get('product_id')

        key = f"{product_type}:{product_id}"

        cart = json.loads(request.COOKIES.get('cart', '{}'))

        if product_type == "car":
            car = get_object_or_404(Car, pk=product_id)
            if car.status != 'in_stock':
                return JsonResponse({'status': 'error', 'message': 'Автомобиль недоступен'})
            cart[key] = 1

        elif product_type == "part":
            part = get_object_or_404(Part, pk=product_id)
            cart[key] = cart.get(key, 0) + 1

        response = JsonResponse({'status': 'success', 'cart': cart})
        response.set_cookie('cart', json.dumps(cart), path='/')
        return response



@login_required
def cart_view(request):
    cart = json.loads(request.COOKIES.get('cart', '{}'))
    cart_items = []
    total = 0

    for key, quantity in cart.items():
        ptype, pid = key.split(':')
        
        if ptype == "car":
            car = get_object_or_404(Car, pk=pid)
            item_total = car.price * quantity
            cart_items.append({
                'type': 'car',
                'product': car,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total
        
        elif ptype == "part":
            part = get_object_or_404(Part, pk=pid)
            item_total = part.price * quantity
            cart_items.append({
                'type': 'part',
                'product': part,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })



@login_required
def update_cart(request):
    if request.method != "POST":
        return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=400)

    product_id = request.POST.get("product_id")
    quantity = request.POST.get("quantity")
    action = request.POST.get("action")
    product_type = request.POST.get("type")
    if product_type not in ["car", "part"]:
        return JsonResponse({'status': 'error', 'message': 'Некорректный тип товара'}, status=400)


    if not product_id or product_id.lower() == "null":
        return JsonResponse({'status': 'error', 'message': 'Некорректный product_id'}, status=400)

    cart = json.loads(request.COOKIES.get("cart", "{}"))

    key = f"{product_type}:{product_id}"

    if action == "remove" or quantity == "0":
        if key in cart:
            del cart[key]

    elif action == "update_quantity":
        try:
            qty = int(quantity)
            if qty > 0:
                cart[key] = qty
            else:
                if key in cart:
                    del cart[key]
        except ValueError:
            return JsonResponse({'status': 'error', 'message': 'Некорректное количество'}, status=400)

    response = JsonResponse({'status': 'success', 'cart': cart})
    response.set_cookie("cart", json.dumps(cart), path='/')
    return response


@login_required
def checkout(request):
    cart = json.loads(request.COOKIES.get('cart', '{}'))
    user = request.user

    if request.method == 'POST' and cart:
        form = UserCheckoutForm(request.POST, instance=user)

        if form.is_valid():
            form.save()

            sale = Sale.objects.create(
                customer=user,
                total_price=0,
                status='pending'
            )

            total_price = 0

            for key, quantity in cart.items():
                ptype, pid = key.split(':')

                if ptype == "car":
                    car = get_object_or_404(Car, pk=pid)
                    SaleItem.objects.create(
                        sale=sale,
                        car=car,
                        price_at_sale=car.price,
                        quantity=quantity,
                    )
                    total_price += car.price * quantity

                elif ptype == "part":
                    part = get_object_or_404(Part, pk=pid)
                    SaleItem.objects.create(
                        sale=sale,
                        part=part,
                        price_at_sale=part.price,
                        quantity=quantity,
                    )
                    total_price += part.price * quantity

            sale.total_price = total_price
            sale.save()

            response = redirect('order_history')
            response.delete_cookie('cart')
            return response

    form = UserCheckoutForm(instance=user)
    return render(request, 'checkout.html', {'form': form})




@login_required
def order_history(request):
    sales = Sale.objects.filter(customer__email=request.user.email).prefetch_related('items')
    return render(request, 'order_history.html', {'orders': sales})


def manager_home(request: WSGIRequest):
    return render(request, 'manager_home.html')

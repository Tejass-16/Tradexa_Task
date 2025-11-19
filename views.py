from django.shortcuts import render


from .models import User, Product, Order
from threading import Thread
from django.db import IntegrityError

def index(request):
    users = User.objects.all()
    products = Product.objects.all()
    orders = Order.objects.all()
    return render(request, 'index.html', {'users': users, 'products': products, 'orders': orders})

def users(request):
    context={}
    users = User.objects.all()
    context['users']=users
    return render(request,'users.html',context)

def orders(request):
    context={}
    orders = Order.objects.all()
    context['orders']=orders
    return render(request,'orders.html',context)

def products(request):
    context={}
    products = Product.objects.all()
    context['products']=products
    return render(request,'products.html',context)


def insert_data(request):
    
    users_data = [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob", "email": "bob@example.com"},
       
    ]
    products_data = [
        {"id": 1, "name": "Laptop", "price": 1000.00},
        {"id": 2, "name": "Smartphone", "price": 700.00},
       
    ]
    orders_data = [
        {"id": 1, "user_id": 1, "product_id": 1, "quantity": 2},
        {"id": 2, "user_id": 2, "product_id": 2, "quantity": 1},
        
    ]
    

'''   
    def insert_users():
        for data in users_data:
            try:
                User.objects.create(**data)
            except IntegrityError:
                print(f"User {data['name']} could not be created. Check for duplicates.")

    def insert_products():
        for data in products_data:
            if data["price"] < 0:
                print(f"Invalid price for product {data['name']}. Skipping...")
                continue 
            try:
                Product.objects.create(**data)
            except IntegrityError:
                print(f"Product {data['name']} could not be created. Check for duplicates.")

    def insert_orders():
        for data in orders_data:
            
            if not User.objects.filter(id=data["user_id"]).exists():
                print(f"Invalid user_id {data['user_id']}. Skipping order.")
                continue
            if not Product.objects.filter(id=data["product_id"]).exists():
                print(f"Invalid product_id {data['product_id']}. Skipping order.")
                continue
            if data["quantity"] <= 0:
                print(f"Invalid quantity {data['quantity']} for order {data['id']}. Skipping...")
                continue
            try:
                Order.objects.create(**data)
            except IntegrityError:
                print(f"Order {data['id']} could not be created. Check for duplicates.")

   
    threads = [
        Thread(target=insert_users),
        Thread(target=insert_products),
        Thread(target=insert_orders),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    return render(request,'index.html')    
''' 


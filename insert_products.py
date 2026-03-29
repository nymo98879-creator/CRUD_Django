import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from product.models import Product

products = [
    {"name": "Laptop", "price": 1200.50, "qty": 5, "description": "Gaming Laptop", "is_active": True},
    {"name": "Smartphone", "price": 799.99, "qty": 10, "description": "Latest model smartphone", "is_active": True},
    {"name": "Headphones", "price": 199.99, "qty": 50, "description": "Wireless headphones", "is_active": True},
    {"name": "Keyboard", "price": 49.99, "qty": 20, "description": "Mechanical keyboard", "is_active": True},
]

for p in products:
    obj, created = Product.objects.get_or_create(name=p['name'], defaults=p)
    if created:
        print(f"Inserted: {p['name']}")
    else:
        print(f"Skipped (already exists): {p['name']}")

print("Done!")
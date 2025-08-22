from decimal import Decimal, InvalidOperation
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Product

def homepage(request):
    if request.method == "POST":
        # read raw inputs (no .strip() rules or required checks)
        name = request.POST.get("name")
        category = request.POST.get("category")
        price_raw = request.POST.get("price")
        qty_raw = request.POST.get("quantity")
        color = request.POST.get("color")
        image_file = request.FILES.get("image")

        errors = {}

        # minimal type parsing so we can show "Invalid field" per input if it can't be parsed
        try:
            price = Decimal(price_raw) if price_raw is not None else None
        except (InvalidOperation, TypeError, ValueError):
            errors["price"] = "Invalid field"

        try:
            quantity = int(qty_raw) if qty_raw is not None else None
        except (TypeError, ValueError):
            errors["quantity"] = "Invalid field"

        # if name/category missing entirely, mark as invalid (no other checks)
        if name is None:
            errors["name"] = "Invalid field"
        if category is None:
            errors["category"] = "Invalid field"

        if not errors:
            try:
                Product.objects.create(
                    name=name,
                    category=category,
                    price=price,
                    quantity=quantity,
                    color=color,
                    image=image_file,
                )
                messages.success(request, "Product has been added successfully.")
                return redirect("homepage")
            except Exception:
                # if model save fails for any reason, mark all as invalid generically
                errors = {
                    "name": "Invalid field",
                    "category": "Invalid field",
                    "price": "Invalid field",
                    "quantity": "Invalid field",
                    "color": "Invalid field",
                    # image error will still be visible via server logs; you can add UI if you want
                }

        products = Product.objects.order_by("-created_at")
        return render(
            request,
            "index.html",
            {"products": products, "form_errors": errors, "form_values": request.POST},
        )

    products = Product.objects.order_by("-created_at")
    return render(request, "index.html", {"products": products})

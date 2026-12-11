import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]

print("=== Each order ===")
total_sales = 0
total_delivery = 0
for order in orders:
    product_price = shop_utils.order_total(order)
    delivery = shop_utils.delivery_charge(order["district"])
    total_sales += product_price
    total_delivery += delivery
    print(f"Order {order['id']}: products Tk {product_price}, delivery Tk {delivery}")

print(f"Total sales: Tk {total_sales}")
print(f"Total delivery charge: Tk {total_delivery}")
print(f"Total to be collected: Tk {total_sales + total_delivery}")

product_sales = {}
for order in orders:
    for item in order["items"]:
        name = item["name"]
        if name not in product_sales:
            product_sales[name] = {"qty": 0, "amount": 0}
        product_sales[name]["qty"] += item["qty"]
        product_sales[name]["amount"] += item["price"] * item["qty"]

print("\n=== Sales by product ===")
for name, data in product_sales.items():
    print(f"{name}: {data['qty']} sold, Tk {data['amount']}")

district_sales = {}
for order in orders:
    d = order["district"]
    district_sales[d] = district_sales.get(d, 0) + shop_utils.order_total(order)

print("\n=== Sales by district ===")
for d, amount in district_sales.items():
    print(f"{d}: Tk {amount}")

top_district = max(district_sales, key=district_sales.get)
print(f"Top district: {top_district} (Tk {district_sales[top_district]})")

customer_spent = {}
for order in orders:
    c = order["customer"]
    customer_spent[c] = customer_spent.get(c, 0) + shop_utils.order_total(order)

top_customer = max(customer_spent, key=customer_spent.get)
print(f"\nTop customer: {top_customer} (Tk {customer_spent[top_customer]})")

biggest = max(orders, key=shop_utils.order_total)
print(f"Biggest order: {biggest['id']} (Tk {shop_utils.order_total(biggest)})")

districts = set()
for order in orders:
    districts.add(order["district"])
print(f"Distinct districts: {len(districts)} -> {sorted(districts)}")
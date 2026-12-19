# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System
import datetime
import math

import billing_utils as bu

inventory = {
    "P101": {"name": "Rice 5kg", "price": 320.0, "stock": 50, "category": "Grocery"},
    "P102": {"name": "Cooking Oil 1L", "price": 150.0, "stock": 40, "category": "Grocery"},
    "P201": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P202": {"name": "Pen Pack", "price": 45.0, "stock": 80, "category": "Stationery"},
    "P301": {"name": "Headphones", "price": 899.0, "stock": 15, "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1299.0, "stock": 10, "category": "Electronics"},
}
promo_categories = {"Electronics", "Stationery"}
cart = []  # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<8}{'Name':<18}{'Category':<13}{'Price':>8}{'Stock':>7}")
    for code, item in inventory.items():
        print(f"{code:<8}{item['name']:<18}{item['category']:<13}{item['price']:>8.2f}{item['stock']:>7}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}.")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    print("\n" + "=" * 51)
    print(f"{'INVOICE':^51}")
    print(f"Date: {datetime.datetime.now():%Y-%m-%d %H:%M:%S}")
    print("=" * 51)
    print(f"{'No':<4}{'Item':<20}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    subtotal = 0.0
    purchased_categories = set()
    for i, (code, qty) in enumerate(cart, 1):
        item = inventory[code]
        print(bu.format_line(i, item["name"], qty, item["price"]))
        subtotal += item["price"] * qty
        purchased_categories.add(item["category"])
    rate = bu.tiered_discount_rate(subtotal)
    discount = round(subtotal * rate, 2)
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    total = bu.round_up_rupee(taxable + gst)
    print("-" * 51)
    print(f"{'Subtotal':<39}{subtotal:>12.2f}")
    print(f"{f'Discount ({rate:.0%})':<39}{-discount:>12.2f}")
    print(f"{'GST (18%)':<39}{gst:>12.2f}")
    print(f"{'TOTAL PAYABLE (rounded up)':<39}{total:>12.2f}")
    print("=" * 51)
    print("Unique categories purchased:", sorted(purchased_categories))
    print("Promo categories matched   :", sorted(purchased_categories & promo_categories))
    print("Promo categories NOT bought:", sorted(promo_categories - purchased_categories))
    print("Categories outside promo   :", sorted(purchased_categories - promo_categories))
    print(f"(sqrt-based loyalty points: {math.isqrt(total)})")
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory\n2. Add to cart\n3. Checkout\n0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            checkout()
        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()

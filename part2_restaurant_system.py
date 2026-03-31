"""
Assignment: Part 2 - Data Structures
Theme: Restaurant Menu & Order Management System
Tasks Covered:
1. Explore the Menu
2. Cart Operations
3. Inventory Tracker with Deep Copy
4. Daily Sales Log Analysis

Student Name: ____________________
Student ID: ______________________

Description:
This program solves all four tasks of the Restaurant Menu & Order
Management System assignment using Python core data structures such as
lists, dictionaries, nested dictionaries, loops, conditions, and deep copy.
"""

import copy

# ------------------------------------------------------------
# GIVEN DATA
# ------------------------------------------------------------

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# ------------------------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------------------------

def print_line():
    print("=" * 60)


def print_cart(cart):
    """Print the current cart state."""
    print("Current Cart State:")

    if len(cart) == 0:
        print("Cart is empty.")
    else:
        for entry in cart:
            item_total = entry["quantity"] * entry["price"]
            print(f'{entry["item"]:<18} x{entry["quantity"]}   ₹{item_total:.2f}')

    print("-" * 40)
    print()


def add_to_cart(cart, item_name, quantity):
    """Add an item to the cart after checking menu and availability."""
    if item_name not in menu:
        print(f'Cannot add "{item_name}" - item does not exist in the menu.')
        return

    if not menu[item_name]["available"]:
        print(f'Cannot add "{item_name}" - item is currently unavailable.')
        return

    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += quantity
            print(f'"{item_name}" already exists in cart. Quantity updated to {entry["quantity"]}.')
            return

    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })
    print(f'Added "{item_name}" x{quantity} to cart.')


def remove_from_cart(cart, item_name):
    """Remove an item from the cart by name."""
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f'"{item_name}" removed from cart.')
            return

    print(f'Cannot remove "{item_name}" - item not found in cart.')


def update_quantity(cart, item_name, new_quantity):
    """Update the quantity of an item already present in the cart."""
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = new_quantity
            print(f'Quantity of "{item_name}" updated to {new_quantity}.')
            return

    print(f'Cannot update "{item_name}" - item not found in cart.')


def print_inventory(title, inventory_data):
    """Print inventory in a neat format."""
    print(title)
    print("-" * 60)
    for item_name, details in inventory_data.items():
        print(
            f'{item_name:<18} Stock: {details["stock"]:<3} '
            f'Reorder Level: {details["reorder_level"]}'
        )
    print()


def print_revenue_table(sales_data):
    """Print total revenue per day."""
    print("Revenue Per Day")
    print("-" * 60)
    for date, orders in sales_data.items():
        daily_total = 0.0
        for order in orders:
            daily_total += order["total"]
        print(f"{date}   ₹{daily_total:.2f}")
    print()


def find_best_selling_day(sales_data):
    """Return the date with the highest total revenue and its amount."""
    best_day = ""
    highest_revenue = 0.0

    for date, orders in sales_data.items():
        daily_total = 0.0
        for order in orders:
            daily_total += order["total"]

        if daily_total > highest_revenue:
            highest_revenue = daily_total
            best_day = date

    return best_day, highest_revenue

# ------------------------------------------------------------
# TASK 1 - EXPLORE THE MENU
# ------------------------------------------------------------

print_line()
print("RESTAURANT MENU & ORDER MANAGEMENT SYSTEM")
print("TASK 1 - EXPLORE THE MENU")
print_line()
print()

categories = []

for item_name, details in menu.items():
    category = details["category"]
    if category not in categories:
        categories.append(category)

for category in categories:
    print(f"===== {category} =====")

    for item_name, details in menu.items():
        if details["category"] == category:
            price = details["price"]

            if details["available"]:
                status = "[Available]"
            else:
                status = "[Unavailable]"

            print(f"{item_name:<18} ₹{price:>6.2f}   {status}")

    print()

total_items = len(menu)

available_items = 0
for details in menu.values():
    if details["available"]:
        available_items += 1

most_expensive_item = ""
highest_price = 0.0

for item_name, details in menu.items():
    if details["price"] > highest_price:
        highest_price = details["price"]
        most_expensive_item = item_name

items_under_150 = {}
for item_name, details in menu.items():
    if details["price"] < 150:
        items_under_150[item_name] = details["price"]

print_line()
print("MENU SUMMARY")
print_line()
print(f"Total number of items on the menu      : {total_items}")
print(f"Total number of available items        : {available_items}")
print(f"Most expensive item                    : {most_expensive_item} - ₹{highest_price:.2f}")
print("Items priced under ₹150                :")
for item_name, price in items_under_150.items():
    print(f"  - {item_name} - ₹{price:.2f}")

print()

# ------------------------------------------------------------
# TASK 2 - CART OPERATIONS
# ------------------------------------------------------------

print_line()
print("TASK 2 - CART OPERATIONS")
print_line()
print()

cart = []

print("Step 1: Add Paneer Tikka x 2")
add_to_cart(cart, "Paneer Tikka", 2)
print_cart(cart)

print("Step 2: Add Gulab Jamun x 1")
add_to_cart(cart, "Gulab Jamun", 1)
print_cart(cart)

print("Step 3: Add Paneer Tikka x 1")
add_to_cart(cart, "Paneer Tikka", 1)
print_cart(cart)

print("Step 4: Try to add Mystery Burger")
add_to_cart(cart, "Mystery Burger", 1)
print_cart(cart)

print("Step 5: Try to add Chicken Wings")
add_to_cart(cart, "Chicken Wings", 1)
print_cart(cart)

print("Step 6: Remove Gulab Jamun")
remove_from_cart(cart, "Gulab Jamun")
print_cart(cart)

subtotal = 0.0
for entry in cart:
    subtotal += entry["quantity"] * entry["price"]

gst = subtotal * 0.05
total_payable = subtotal + gst

print("========== Order Summary ==========")
for entry in cart:
    item_total = entry["quantity"] * entry["price"]
    print(f'{entry["item"]:<18} x{entry["quantity"]:<4} ₹{item_total:.2f}')
print("------------------------------------")
print(f"Subtotal:                ₹{subtotal:.2f}")
print(f"GST (5%):                ₹{gst:.2f}")
print(f"Total Payable:           ₹{total_payable:.2f}")
print("====================================")
print()

# ------------------------------------------------------------
# TASK 3 - INVENTORY TRACKER WITH DEEP COPY
# ------------------------------------------------------------

print_line()
print("TASK 3 - INVENTORY TRACKER WITH DEEP COPY")
print_line()
print()

inventory_backup = copy.deepcopy(inventory)

print("Step 1: Creating a deep copy backup of inventory.")
print("Step 2: Manually changing stock of Paneer Tikka in original inventory.")
inventory["Paneer Tikka"]["stock"] = 99

print()
print_inventory("Original Inventory after manual change:", inventory)
print_inventory("Inventory Backup (should remain unchanged):", inventory_backup)

inventory = copy.deepcopy(inventory_backup)
print("Step 3: Inventory restored to original state using backup.")
print()

print("Step 4: Simulating order fulfilment using final cart.")
for entry in cart:
    item_name = entry["item"]
    quantity_needed = entry["quantity"]
    available_stock = inventory[item_name]["stock"]

    print(f'Processing item: {item_name}')
    print(f'Quantity needed: {quantity_needed}')
    print(f'Available stock: {available_stock}')

    if available_stock >= quantity_needed:
        inventory[item_name]["stock"] -= quantity_needed
        print(f'Stock deducted successfully. New stock: {inventory[item_name]["stock"]}')
    else:
        print(f'Warning: Insufficient stock for {item_name}. Only {available_stock} unit(s) available.')
        inventory[item_name]["stock"] = 0
        print(f'All available stock deducted. New stock: {inventory[item_name]["stock"]}')

    print()

print("Step 5: Checking for reorder alerts.")
for item_name, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(
            f'⚠ Reorder Alert: {item_name} — Only {details["stock"]} unit(s) left '
            f'(reorder level: {details["reorder_level"]})'
        )

print()

print_inventory("Final Inventory after order fulfilment:", inventory)
print_inventory("Inventory Backup (original protected copy):", inventory_backup)

# ------------------------------------------------------------
# TASK 4 - DAILY SALES LOG ANALYSIS
# ------------------------------------------------------------

print_line()
print("TASK 4 - DAILY SALES LOG ANALYSIS")
print_line()
print()

print("Step 1: Calculating total revenue for each day.")
print_revenue_table(sales_log)

best_day, highest_revenue = find_best_selling_day(sales_log)
print(f"Best-selling day before update: {best_day} with revenue ₹{highest_revenue:.2f}")
print()

print("Step 2: Finding the most ordered item across all individual orders.")
item_order_count = {}

for date, orders in sales_log.items():
    for order in orders:
        for item in order["items"]:
            if item not in item_order_count:
                item_order_count[item] = 1
            else:
                item_order_count[item] += 1

most_ordered_item = ""
highest_count = 0

for item, count in item_order_count.items():
    if count > highest_count:
        highest_count = count
        most_ordered_item = item

print(f"Most ordered item: {most_ordered_item} ({highest_count} times)")
print()

print("Step 3: Adding a new day to sales_log.")
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

print("Updated sales log after adding 2025-01-05:")
print_revenue_table(sales_log)

updated_best_day, updated_highest_revenue = find_best_selling_day(sales_log)
print(f"Best-selling day after update: {updated_best_day} with revenue ₹{updated_highest_revenue:.2f}")
print()

print("Step 4: Printing all orders in numbered format using enumerate.")
all_orders = []

for date, orders in sales_log.items():
    for order in orders:
        all_orders.append((date, order))

for number, order_data in enumerate(all_orders, start=1):
    date = order_data[0]
    order = order_data[1]
    items_text = ", ".join(order["items"])
    print(
        f'{number}.  [{date}] Order #{order["order_id"]}  — '
        f'₹{order["total"]:.2f} — Items: {items_text}'
    )

print()
print_line()
print("All four tasks completed successfully.")
print_line()

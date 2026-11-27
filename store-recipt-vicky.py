STORE_NAME = "VICKY BOY GADGETS"

# ---------- TASK 1: Collect customer information ----------
customer_name = input("Enter customer's full name: ")
account_balance = float(input("Enter account balance (₦): "))
membership_input = input("Does the customer have a membership card? (True/False): ")
is_member = membership_input.strip().lower() == "true"

receipts = []  # stores one receipt record per purchase
another_purchase = "yes"

# ---------- TASK 5: While loop for repeat purchases ----------
while another_purchase == "yes":
    number_of_products = int(input("\nHow many different products do you want to buy? "))

    products = []
    total_amount = 0
    total_items = 0

    # ---------- TASK 2: For loop for multiple products ----------
    for i in range(number_of_products):
        print(f"\n--- Product {i + 1} ---")
        product_name = input("Product name: ")
        unit_price = float(input("Unit price (₦): "))
        quantity = int(input("Quantity: "))

        # TASK 3: Multiplication and addition
        subtotal = unit_price * quantity
        total_amount = total_amount + subtotal
        total_items = total_items + quantity

        products.append((product_name, quantity, unit_price, subtotal))

    # ---------- TASK 3: Other arithmetic operators ----------
    if total_items % 2 == 0:
        even_or_odd = "Even"
    else:
        even_or_odd = "Odd"

    first_price_squared = products[0][2] ** 2 if products else 0
    groups_of_two = total_items // 2

    # ---------- TASK 4A: Discount ----------
    if total_items >= 5:
        discount = total_amount * 0.10
    else:
        discount = 0
    final_amount = total_amount - discount

    # ---------- TASK 4B: Purchase category ----------
    if total_amount >= 100000:
        purchase_category = "Premium Purchase"
    else:
        purchase_category = "Regular Purchase"

    # ---------- TASK 4C: Payment verification ----------
    if account_balance > final_amount:
        account_balance = account_balance - final_amount
        payment_status = "Payment Successful"
    elif account_balance == final_amount:
        account_balance = account_balance - final_amount
        payment_status = "Payment Successful (No remaining balance)"
    else:
        payment_status = "Insufficient Balance"

    # ---------- TASK 4D: Delivery eligibility ----------
    if (final_amount >= 50000 and total_items >= 3) or is_member:
        free_delivery = "Yes"
    else:
        free_delivery = "No"

    receipts.append({
        "products": products,
        "total_items": total_items,
        "total_amount": total_amount,
        "discount": discount,
        "final_amount": final_amount,
        "payment_status": payment_status,
        "remaining_balance": account_balance,
        "purchase_category": purchase_category,
        "free_delivery": free_delivery,
        "even_or_odd": even_or_odd,
        "groups_of_two": groups_of_two,
        "first_price_squared": first_price_squared,
    })

    print(f"\nPurchase processed: {payment_status}")

    another_purchase = input("\nDo you want to make another purchase? (yes/no): ").strip().lower()
    while another_purchase not in ("yes", "no"):
        another_purchase = input("Please type yes or no: ").strip().lower()

# ---------- TASK 6: Sales receipt ----------
print("\n" + "=" * 52)
print(f"{STORE_NAME:^52}")
print(f"{'SALES RECEIPT':^52}")
print("=" * 52)
print(f"Customer: {customer_name}")
print(f"Member: {'Yes' if is_member else 'No'}")

for number, receipt in enumerate(receipts, start=1):
    print("-" * 52)
    print(f"Purchase #{number}")
    print(f"{'Product':<16}{'Qty':>5}{'Unit Price':>14}{'Subtotal':>14}")
    for name, qty, price, sub in receipt["products"]:
        print(f"{name:<16}{qty:>5}{'₦' + format(price, ',.2f'):>14}{'₦' + format(sub, ',.2f'):>14}")
    print("-" * 52)
    print(f"Total items purchased : {receipt['total_items']}")
    print(f"Total purchase amount : ₦{receipt['total_amount']:,.2f}")
    print(f"Discount received     : ₦{receipt['discount']:,.2f}")
    print(f"Final amount payable  : ₦{receipt['final_amount']:,.2f}")
    print(f"Payment status        : {receipt['payment_status']}")
    print(f"Remaining balance     : ₦{receipt['remaining_balance']:,.2f}")
    print(f"Purchase category     : {receipt['purchase_category']}")
    print(f"Free delivery         : {receipt['free_delivery']}")
    print(f"Quantity type         : {receipt['even_or_odd']}")
    print(f"Groups of 2 items     : {receipt['groups_of_two']}")
    print(f"First price squared   : {receipt['first_price_squared']:,.2f}")

print("=" * 52)
print(f"{'Thank you for shopping with us!':^52}")
print("=" * 52)
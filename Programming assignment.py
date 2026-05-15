# -- Lists to store sales data --
product_names = []
product_prices = []
product_quantities = []
product_totals = []


# -- Function 1: Calculate discount based on total --
def get_discount(total):
    if total >= 500:
        discount = 0.15
    elif total >= 200:
        discount = 0.10
    elif total >= 100:
        discount = 0.05
    else:
        discount = 0.0
    return discount


# -- Function 2: Add a new sale --
def add_sale():
    print("ADD NEW SALE")

    name = input("Enter product name: ")
    price = float(input("Enter price per unit (Le): "))
    quantity = int(input("Enter quantity sold: "))

    # Calculate total for this product
    total = price * quantity

    # Get discount
    discount_rate = get_discount(total)
    discount_amount = total * discount_rate
    final_total = total - discount_amount

    # Save to lists
    product_names.append(name)
    product_prices.append(price)
    product_quantities.append(quantity)
    product_totals.append(final_total)

    print("")
    print("Sale recorded successfully!")
    print("Product  : " + name)
    print("Price    : Le " + str(price))
    print("Quantity : " + str(quantity))
    print("Subtotal : Le " + str(round(total, 2)))

    if discount_rate > 0:
        print("Discount : " + str(int(discount_rate * 100)) + "% off  (-Le " + str(round(discount_amount, 2)) + ")")

    print("Total    : Le " + str(round(final_total, 2)))


# -- Function 3: View all sales --
def view_sales():
    print("ALL SALES")

    if len(product_names) == 0:
        print("No sales recorded yet. Please add a sale first.")
        return

    for i in range(len(product_names)):
        print(str(i + 1) + ". " + product_names[i] +
              "  |  Qty: " + str(product_quantities[i]) +
              "  |  Total: Le " + str(round(product_totals[i], 2)))


    print("Number of sales: " + str(len(product_names)))


# -- Function 4: Show sales summary --
def show_summary():
    print("SALES SUMMARY")

    if len(product_names) == 0:
        print("No sales recorded yet. Please add a sale first.")
        return

    grand_total = 0
    best_product = product_names[0]
    best_total = product_totals[0]

    for i in range(len(product_names)):
        grand_total = grand_total + product_totals[i]
        if product_totals[i] > best_total:
            best_total = product_totals[i]
            best_product = product_names[i]

    average_sale = grand_total / len(product_names)

    print("Total Sales    : " + str(len(product_names)))
    print("Grand Total    : Le " + str(round(grand_total, 2)))
    print("Average Sale   : Le " + str(round(average_sale, 2)))
    print("Best Product   : " + best_product + " (Le " + str(round(best_total, 2)) + ")")


# MAIN PROGRAM
print("  Welcome to SBSC")
print("  Small Business Sales Calculator")
print("  Powered by SDG 8 - Economic Growth")

choice = ""

while choice != "0":

    print("")
    print("  MAIN MENU")
    print("  1. Add Sale")
    print("  2. View All Sales")
    print("  3. Sales Summary")
    print("  0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_sale()
    elif choice == "2":
        view_sales()
    elif choice == "3":
        show_summary()
    elif choice == "0":
        print("Thank you for using SBSC. Goodbye!")
    else:
        print("Invalid choice. Please enter 1, 2, 3 or 0.")
from models.product import Product, PhysicalProduct, DigitalProduct
from storage.manager import StorageManager
from services.inventory import InventoryService, InventoryAnalytics

import gzip
import shutil
import os


storage = StorageManager()
inventory = InventoryService(storage)
analytics = InventoryAnalytics(storage)


def add_product():
    print("\n--- Add Product ---")

    try:
        sku = input("Enter Product SKU: ")
        name = input("Enter Product Name: ")
        price = float(input("Enter Product Price: "))
        stock = int(input("Enter Stock Quantity: "))

        print("\n1. Standard Product")
        print("2. Physical Product")
        print("3. Digital Product")

        choice = input("Select Product Type: ")

        if choice == "1":
            product = Product(sku, name, price, stock)

        elif choice == "2":
            weight = float(input("Enter Product Weight (kg): "))
            product = PhysicalProduct(
                sku, name, price, stock, weight
            )

        elif choice == "3":
            product = DigitalProduct(sku, name, price, stock)

        else:
            print("Invalid product type!")
            return

        inventory.add_product(product)
        print("Product added successfully!")

    except ValueError as error:
        print("Error:", error)


def view_products():
    print("\n--- Product List ---")

    products = inventory.get_products()

    if not products:
        print("No products found.")
        return

    for product in products:
        print("--------------------")
        print("SKU:", product["sku"])
        print("Name:", product["name"])
        print("Price:", product["price"])
        print("Stock:", product["stock"])
        print("Type:", product.get("type", "Standard"))


def sell_product():
    print("\n--- Sell Product ---")

    try:
        sku = input("Enter Product SKU: ")
        quantity = int(input("Enter Quantity: "))

        sale = inventory.sell_product(sku, quantity)

        print("Sale completed successfully!")
        print("Product:", sale["name"])
        print("Quantity:", sale["quantity"])
        print("Total Amount:", sale["total"])

    except ValueError as error:
        print("Error:", error)


def view_low_stock():
    print("\n--- Low Stock Products ---")

    products = inventory.get_low_stock()

    if not products:
        print("No low stock products.")
        return

    for product in products:
        print(product)


def view_product_names():
    print("\n--- Product Names ---")

    names = analytics.product_names()

    if not names:
        print("No products found.")
        return

    for name in names:
        print(name)


def view_stock_status():
    print("\n--- Stock Status ---")

    status = analytics.stock_status()

    print("Total Products:", status["total_product"])
    print("Total Stock:", status["total_stock"])


def view_total_revenue():
    print("\n--- Total Sales Revenue ---")

    revenue = analytics.total_revenue()

    print("Total Revenue: ₹", revenue)


def view_recent_sales():
    print("\n--- Recent Sales ---")

    sales = analytics.recent_sales()

    if not sales:
        print("No sales records found.")
        return

    for sale in sales:
        print(sale)


def compress_sales_records():
    print("\n--- Compress Sales Records ---")

    source = storage.sales_file
    destination = source + ".gz"

    if not os.path.exists(source):
        print("Sales file not found.")
        return

    try:
        with open(source, "rb") as file_in:
            with gzip.open(destination, "wb") as file_out:
                shutil.copyfileobj(file_in, file_out)

        print("Sales records compressed successfully!")

    except OSError as error:
        print("Compression error:", error)


def main():
    while True:
        print("\n================================")
        print(" INTELLIGENT RETAIL SYSTEM")
        print("================================")
        print("1. Add Standard Product")
        print("2. Add Physical Product")
        print("3. Add Digital Product")
        print("4. View Products")
        print("5. Sell Product")
        print("6. View Low Stock Products")
        print("7. View Product Names")
        print("8. View Stock Status")
        print("9. View Total Sales Revenue")
        print("10. View Recent Sales")
        print("11. Compress Sales Records")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            add_product()

        elif choice == "3":
            add_product()

        elif choice == "4":
            view_products()

        elif choice == "5":
            sell_product()

        elif choice == "6":
            view_low_stock()

        elif choice == "7":
            view_product_names()

        elif choice == "8":
            view_stock_status()

        elif choice == "9":
            view_total_revenue()

        elif choice == "10":
            view_recent_sales()

        elif choice == "11":
            compress_sales_records()

        elif choice == "0":
            print("Thank you for using Intelligent Retail System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

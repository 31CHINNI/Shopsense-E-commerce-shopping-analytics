
from dataclasses import dataclass, asdict


# Lambda function
calculate_total = lambda price, quantity: price * quantity


# Dataclass
@dataclass
class Product:
    name: str
    price: float
    quantity: int
    total: float


# Function to accept valid price
def get_price():

    while True:
        try:
            price = float(input("Enter Product Price: "))

            if price < 0:
                print("Price cannot be negative.")
            else:
                return price

        except ValueError:
            print("Invalid input! Enter a number.")


# Function to accept valid quantity
def get_quantity():

    while True:
        try:
            quantity = int(input("Enter Product Quantity: "))

            if quantity < 0:
                print("Quantity cannot be negative.")
            else:
                return quantity

        except ValueError:
            print("Invalid input! Enter a valid integer.")


# Function to add product
def add_product(products):

    print("\n--- ADD PRODUCT DETAILS ---")

    name = input("Enter Product Name: ").strip()

    if not name:
        print("Product name cannot be empty.")
        return

    price = get_price()

    quantity = get_quantity()

    total = calculate_total(price, quantity)

    product = Product(
        name,
        price,
        quantity,
        total
    )

    products.append(product)

    print("\nProduct Record Added Successfully!")


# Function to display one product
def display_product(product):

    print("\nProduct Name:", product.name)
    print("Product Price:", product.price)
    print("Product Quantity:", product.quantity)
    print("Total Price:", product.total)

    print("-" * 50)


# Function to display all products
def display_products(products):

    print("\n--- ALL PRODUCT RECORDS ---")

    if not products:
        print("No Product Records Available.")
        return

    for product in products:
        display_product(product)


# Function to search product
def search_product(products):

    search_name = input("\nEnter Product Name to Search: ").strip()

    for product in products:

        if product.name.lower() == search_name.lower():

            print("\nProduct Found!")
            display_product(product)
            return

    print("Product Record Not Found.")


# Function to display product summary
def product_summary(products):

    if not products:
        print("No Product Records Available.")
        return

    total_products = len(products)

    total_quantity = sum(
        product.quantity for product in products
    )

    total_value = sum(
        product.total for product in products
    )

    highest_product = max(
        products,
        key=lambda product: product.total
    )

    print("\n--- PRODUCT SUMMARY ---")

    print("Total Products:", total_products)
    print("Total Quantity:", total_quantity)
    print("Total Product Value:", total_value)

    print("\nHighest Value Product:")
    print("Name:", highest_product.name)
    print("Value:", highest_product.total)


# Main function
def main():

    products = []

    while True:

        print("\n" + "=" * 50)
        print("              PRODUCT DASHBOARD")
        print("           Product Management System")
        print("=" * 50)

        print("1. Add Product Record")
        print("2. Display All Product Records")
        print("3. Search Product Record")
        print("4. Display Product Summary")
        print("5. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            add_product(products)

        elif choice == "2":
            display_products(products)

        elif choice == "3":
            search_product(products)

        elif choice == "4":
            product_summary(products)

        elif choice == "5":
            print("\nThank You for Using Product Dashboard!")
            break

        else:
            print("Invalid Choice! Please Select 1 to 5.")


# Program execution
if __name__ == "__main__":
    main()

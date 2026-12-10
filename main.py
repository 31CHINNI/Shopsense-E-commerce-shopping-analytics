
# Product Management System

print("================================")
print("       PRODUCT DASHBOARD")
print("================================")

# LAMBDA FUNCTION

calculate_total = lambda price, quantity: price * quantity

# Empty list to store product records
products = []


# Function 1: Accept product details

def get_product_details():

    name = input("Enter Product Name: ")
    price = float(input("Enter Product Price: "))
    quantity = int(input("Enter Product Quantity: "))

    # Create dictionary
    product_record = {}

    product_record["name"] = name
    product_record["price"] = price
    product_record["quantity"] = quantity

    return product_record


# Function 2: Calculate total price

def calculate_price(product_record):

    total = calculate_total(
        product_record["price"],
        product_record["quantity"]
    )

    product_record["total"] = total


# Function 3: Display all product records

def display_products():

    if len(products) == 0:
        print("\nNo Product Records Available.")
        return

    print("\n========== PRODUCT RECORDS ==========")

    for p in products:

        print("\nProduct Name:", p["name"])
        print("Product Price:", p["price"])
        print("Product Quantity:", p["quantity"])
        print("Total Price:", p["total"])

        print("--------------------------------")


# Function 4: Search product using name

def search_product():

    search_name = input("Enter Product Name to Search: ")

    found = False

    for p in products:

        if p["name"].lower() == search_name.lower():

            print("\nProduct Found!")
            print("Product Name:", p["name"])
            print("Product Price:", p["price"])
            print("Product Quantity:", p["quantity"])
            print("Total Price:", p["total"])

            found = True
            break

    if not found:
        print("Product Record Not Found.")


# Function 5: Main Menu

def main():

    while True:

        print("\n========== PRODUCT DASHBOARD MENU ==========")
        print("1. Add Product Record")
        print("2. Display All Product Records")
        print("3. Search Product Record")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":

            print("\nEnter Product Details")

            product_record = get_product_details()

            calculate_price(product_record)

            products.append(product_record)

            print("\nProduct Record Added Successfully!")

        elif choice == "2":

            display_products()

        elif choice == "3":

            search_product()

        elif choice == "4":

            print("\nThank You for Using Product Dashboard!")
            break

        else:

            print("\nInvalid Choice! Please Select 1 to 4.")


# Calling Main Function

main()

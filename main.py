
products = []

# First for loop: Taking input from user
n = int(input("How many products do you want to add? "))

for i in range(n):
    print("\nEnter Product Details")

    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)


# Second for loop: Displaying the product list
print("\n========== PRODUCT LIST ==========")

for product in products:
    print("Product Name:", product["name"])
    print("Price:", product["price"])
    print("Quantity:", product["quantity"])
    print("----------------------")
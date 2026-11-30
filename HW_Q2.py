products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}
price_of_mouse = products.get("Mouse")
print(f"Price of mouse is {price_of_mouse}")
products["Keyboard"] = 1200
print("products: ", products)
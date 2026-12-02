# Baadme samajhne ka try karna
class product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display(self):
        print("Product Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)


class product_management_system:
    def __init__(self):
        self.product_dict = {
            "dal": 100,
            "rice": 200,
            "wheat": 150
        }
        self.bill = []

    def display_products(self):
        print("\nAvailable Products:")
        for product, price in self.product_dict.items():
            print(f"{product}: Rs.{price}")

    def purchase_product(self):
        while True:
            try:
                name = input(
                    "\nEnter product name (or 'exit' to quit): "
                ).lower()

                if name == 'exit':
                    break

                if name not in self.product_dict:
                    print("Product not found. Please try again.")
                    continue

                quantity = int(input("Enter the quantity: "))

                if quantity <= 0:
                    print("Quantity must be a positive integer.")
                    continue

                price = self.product_dict[name]

                p = product(name, price, quantity)
                self.bill.append(p)

                total_cost = price * quantity

                print(
                    f"Added {quantity} of {name}. "
                    f"Total cost: Rs.{total_cost}"
                )

            except ValueError:
                print("Invalid input. Please enter a valid quantity.")

    def generate_bill(self):
        if not self.bill:
            print("\nNo products purchased.")
            return

        total = 0

        print("\n========== FINAL BILL ==========")

        for p in self.bill:
            p.display()

            amount = p.price * p.quantity
            total += amount

            print("Amount: Rs.", amount)
            print("-------------------------------")

        print("Grand Total: Rs.", total)
        print("================================")


def main():
    obj = product_management_system()

    obj.display_products()
    obj.purchase_product()
    obj.generate_bill()


if __name__ == "__main__":
    main()
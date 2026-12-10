
import threading

# Create Order class
class Order:

    def __init__(self, order_id, product, quantity, stock):
        self.order_id = order_id
        self.product = product
        self.quantity = quantity
        self.stock = stock
        self.valid = False

    # Place Order method
    def place_order(self):
        try:
            print("\n--- Order Processing ---")

            if not self.order_id.isdigit():
                raise ValueError("Invalid Order ID!")

            if self.quantity <= 0:
                raise ValueError("Quantity must be greater than 0!")

            if self.quantity > self.stock:
                raise ValueError("Ordered quantity exceeds available stock!")

            print("Order placed successfully!")
            self.valid = True

        except ValueError as e:
            print("Error:", e)

    # Update Stock method
    def update_stock(self):
        if self.valid:
            self.stock = self.stock - self.quantity
            print("\nStock updated successfully!")
        else:
            print("\nStock not updated because order failed!")

    # Display Order method
    def display_order(self):
        print("\n--- Order Details ---")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.stock)


# Main program
try:
    # Accept order details
    oid = input("Enter Order ID: ")
    product = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    # Create Order object
    o = Order(oid, product, quantity, stock)

    # Create two threads
    t1 = threading.Thread(target=o.place_order)
    t2 = threading.Thread(target=o.update_stock)

    # Start Order Processing Thread
    t1.start()
    t1.join()

    # Start Stock Update Thread
    t2.start()
    t2.join()

    # Display updated stock
    o.display_order()

except ValueError as e:
    print("Invalid input:", e)


try:
    # Accept customer details
    name = input("Enter customer name: ")

    if name.strip() == "":
        raise ValueError("Customer name cannot be empty!")

    tickets = int(input("Enter number of tickets: "))

    if tickets <= 0:
        raise ValueError("Number of tickets must be greater than 0!")

    price = float(input("Enter ticket price: "))

    if price <= 0:
        raise ValueError("Ticket price must be greater than 0!")

    # Calculate total cost
    total = tickets * price

    # Display booking details
    print("\n----- Movie Ticket Booking -----")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Cost:", total)

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Invalid input type!")

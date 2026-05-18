# Pizza Order Cost Calculator
# This program calculates the total cost of a pizza order.

# Get user inputs
pizza_size = input("Enter pizza size, small or large: ").lower()
num_toppings = int(input("Enter number of toppings: "))
delivery_distance = float(input("Enter delivery distance in miles: "))

# Determine base pizza cost
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    print("Invalid pizza size. Please enter small or large.")
    exit()

# Calculate toppings cost
toppings_cost = num_toppings * 1

# Calculate delivery fee
if delivery_distance == 0:
    delivery_fee = 0
elif delivery_distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (delivery_distance - 5) * 1

# Calculate total cost
total_cost = base_cost + toppings_cost + delivery_fee

# Display result
print(f"Your total pizza order cost is: ${total_cost:.2f}")
purchase_price = float(input("Enter the purchase price per share: $"))
current_price = float(input("Enter the current stock price per share: $"))
quantity = float(input("Enter the quantity of stock: "))

value_change = (current_price - purchase_price) * quantity

print(f"\nValue Change: ${value_change:.2f}")
if value_change < 0:
    print("Status: You are losing money on this investment.")
else:
    print("Status: You are making a profit on this investment.")
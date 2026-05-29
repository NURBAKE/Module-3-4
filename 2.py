ticker = input("Enter the stock ticker symbol (e.g., MSFT): ").upper()
shares = float(input("Enter the number of shares: "))
cost_per_share = float(input("Enter the cost per share: $"))

amount_invested = shares * cost_per_share

print(f"\nStock: {ticker}")
print(f"Amount Invested: ${amount_invested:.2f}")
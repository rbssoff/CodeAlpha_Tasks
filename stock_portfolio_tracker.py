import csv
from datetime import datetime

def stock_portfolio_tracker():
    """
    A simple stock portfolio tracker that calculates total investment value.
    """
    # Hardcoded stock prices (price per share in USD)
    stock_prices = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "GOOGL": 140.0,
        "MSFT": 370.0,
        "AMZN": 175.0,
        "NVDA": 495.0,
        "META": 355.0
    }

    print("\n📈 Stock Portfolio Tracker 📈")
    print("="*60)
    print("\nAvailable Stocks and Prices:")
    print("-"*60)
    for stock, price in stock_prices.items():
        print(f"{stock:10} ${price:>8.2f} per share")
    print("-"*60)

    portfolio = []
    total_investment = 0.0

    # Get user input
    print("\n📝 Enter your stock portfolio details:")
    print("(Type 'done' when finished)\n")

    while True:
        stock_name = input("Enter stock symbol (e.g., AAPL): ").upper().strip()

        if stock_name.lower() == 'done':
            break

        if stock_name not in stock_prices:
            print(f"❌ Stock '{stock_name}' not found in our database. Try again.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock_name} shares: "))
            if quantity <= 0:
                print("❌ Quantity must be positive!\n")
                continue
        except ValueError:
            print("❌ Invalid quantity. Please enter a number.\n")
            continue

        # Calculate value
        price_per_share = stock_prices[stock_name]
        total_value = price_per_share * quantity

        portfolio.append({
            "Stock": stock_name,
            "Quantity": quantity,
            "Price": price_per_share,
            "Total Value": total_value
        })

        total_investment += total_value
        print(f"✅ Added {quantity} shares of {stock_name} (${total_value:.2f})\n")

    # Display portfolio summary
    if portfolio:
        print("\n" + "="*60)
        print("📊 PORTFOLIO SUMMARY")
        print("="*60)
        print(f"{'Stock':<10} {'Quantity':<10} {'Price/Share':<15} {'Total Value':<15}")
        print("-"*60)

        for item in portfolio:
            print(f"{item['Stock']:<10} {item['Quantity']:<10} ${item['Price']:<14.2f} ${item['Total Value']:<14.2f}")

        print("-"*60)
        print(f"{'TOTAL INVESTMENT VALUE:':<40} ${total_investment:>16.2f}")
        print("="*60)

        # Save to CSV file
        save_option = input("\n💾 Save portfolio to file? (yes/no): ").lower()
        if save_option.startswith('y'):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"portfolio_{timestamp}.csv"

            with open(filename, 'w', newline='') as csvfile:
                fieldnames = ['Stock', 'Quantity', 'Price', 'Total Value']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

                writer.writeheader()
                writer.writerows(portfolio)

                # Add total row
                writer.writerow({
                    'Stock': 'TOTAL',
                    'Quantity': '',
                    'Price': '',
                    'Total Value': total_investment
                })

            print(f"✅ Portfolio saved to '{filename}'")

            # Also save as TXT
            txt_filename = f"portfolio_{timestamp}.txt"
            with open(txt_filename, 'w') as txtfile:
                txtfile.write("STOCK PORTFOLIO SUMMARY\n")
                txtfile.write("="*60 + "\n")
                txtfile.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

                for item in portfolio:
                    txtfile.write(f"{item['Stock']}: {item['Quantity']} shares @ ${item['Price']:.2f} = ${item['Total Value']:.2f}\n")

                txtfile.write("\n" + "-"*60 + "\n")
                txtfile.write(f"Total Investment Value: ${total_investment:.2f}\n")

            print(f"✅ Portfolio also saved to '{txt_filename}'")
    else:
        print("\n⚠️  No stocks added to portfolio.")

# Main execution
if __name__ == "__main__":
    stock_portfolio_tracker()

# Baseline cryptocurrency prices in USD on January 1, 2026
crypto_prices_jan_2026_usd = {
    "BTC": 87412.91,
    "ETH": 2967.07,
    "BNB": 861.53,
    "SOL": 124.48,
    "LTC": 76.77,
    "XRP": 1.84,
    "ADA": 0.3312,
    "DOGE": 0.1172,
}

# Build the numbered menu of available cryptocurrencies
crypto_symbols = list(crypto_prices_jan_2026_usd.keys())
menu_text = ""
for index, symbol in enumerate(crypto_symbols):
    menu_text += f"{index}: {symbol}\n"

# Get the user's currency selection and look up its baseline price
selected_index = int(input(f"Select cryptocurrency by number:\n{menu_text}"))
selected_symbol = crypto_symbols[selected_index]
baseline_price_usd = crypto_prices_jan_2026_usd[selected_symbol]

# Get the current price as a float so decimal values (e.g. ADA, DOGE) work
current_price_usd = float(input(f"Enter current value of {selected_symbol} in USD: "))

# Calculate the dollar and percentage change since Jan 1, 2026
price_increase_usd = current_price_usd - baseline_price_usd
percentage_increase = (price_increase_usd / baseline_price_usd) * 100

print(f"Increase is: ${price_increase_usd:.2f}")
print(f"Percentage increase: {percentage_increase:.2f}%")

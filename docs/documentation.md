# Contributor Documentation (`main.py`)

This document provides a **line-by-line explanation** of [`main.py`](../main.py) so new contributors can understand how the script works and easily extend it.

---

## Full Code Overview

[`main.py`](../main.py) is a 32-line Python script that:
1. Stores January 1, 2026 baseline USD prices for 8 cryptocurrencies.
2. Displays a numbered menu to the user.
3. Reads the user's selected currency and current USD price.
4. Calculates and prints the dollar change and percentage change.

---

## Line-by-Line Explanation

### 1. Baseline Price Dictionary (Lines 1–11)
```python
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
```
- **Line 1:** A comment explaining what the dictionary represents.
- **Lines 2–11:** `crypto_prices_jan_2026_usd` is a Python `dict` mapping each ticker symbol (`str`, e.g., `"BTC"`) to its baseline price in USD (`float`, e.g., `87412.91`).
- **How to extend:** To add another cryptocurrency, simply add a new `"SYMBOL": price` entry inside this dictionary—the menu updates automatically.

---

### 2. Building the Numbered Menu (Lines 13–17)
```python
# Build the numbered menu of available cryptocurrencies
crypto_symbols = list(crypto_prices_jan_2026_usd.keys())
menu_text = ""
for index, symbol in enumerate(crypto_symbols):
    menu_text += f"{index}: {symbol}\n"
```
- **Line 13:** Comment describing the menu-building block.
- **Line 14:** `crypto_prices_jan_2026_usd.keys()` gets all ticker symbols, and `list(...)` converts them into an ordered list `crypto_symbols` (e.g., `["BTC", "ETH", ...]`) so we can look them up by numeric index later.
- **Line 15:** Initializes `menu_text` as an empty string that will hold all menu lines.
- **Line 16:** `enumerate(crypto_symbols)` yields `(index, symbol)` pairs starting at `0` (e.g., `(0, "BTC")`, `(1, "ETH")`, ...).
- **Line 17:** Appends each formatted line (`"0: BTC\n"`) to `menu_text` using an f-string.

---

### 3. Reading User Selection & Looking Up Baseline Price (Lines 19–22)
```python
# Get the user's currency selection and look up its baseline price
selected_index = int(input(f"Select cryptocurrency by number:\n{menu_text}"))
selected_symbol = crypto_symbols[selected_index]
baseline_price_usd = crypto_prices_jan_2026_usd[selected_symbol]
```
- **Line 19:** Comment explaining the selection and lookup step.
- **Line 20:** `input(...)` displays the prompt and `menu_text`, waits for the user to type a number, and `int(...)` converts that text input into an integer stored in `selected_index`.
- **Line 21:** Uses `selected_index` to fetch the matching ticker symbol string from `crypto_symbols` (e.g., `0` → `"BTC"`).
- **Line 22:** Uses `selected_symbol` as the key to look up the stored January 1, 2026 price from `crypto_prices_jan_2026_usd`.

---

### 4. Reading the Current Price (Lines 24–25)
```python
# Get the current price as a float so decimal values (e.g. ADA, DOGE) work
current_price_usd = float(input(f"Enter current value of {selected_symbol} in USD: "))
```
- **Line 24:** Comment noting why `float()` is used instead of `int()`.
- **Line 25:** Prompts the user for the current USD price of `selected_symbol` and converts the input with `float(...)` so decimal values like `0.35` or `90000.50` are preserved accurately.

---

### 5. Calculating & Printing the Results (Lines 27–32)
```python
# Calculate the dollar and percentage change since Jan 1, 2026
price_increase_usd = current_price_usd - baseline_price_usd
percentage_increase = (price_increase_usd / baseline_price_usd) * 100

print(f"Increase is: ${price_increase_usd:.2f}")
print(f"Percentage increase: {percentage_increase:.2f}%")
```
- **Line 27:** Comment explaining the calculation block.
- **Line 28:** Subtracts `baseline_price_usd` from `current_price_usd` to get the dollar change (`price_increase_usd`). Negative values indicate a price drop.
- **Line 29:** Divides `price_increase_usd` by `baseline_price_usd` and multiplies by `100` to convert the ratio into a percentage (`percentage_increase`).
- **Line 31:** Prints the dollar change formatted to 2 decimal places (`:.2f`).
- **Line 32:** Prints the percentage change formatted to 2 decimal places (`:.2f`) with a `%` sign.

---

## Variable Reference Table

| Variable | Type | Purpose |
| :--- | :--- | :--- |
| `crypto_prices_jan_2026_usd` | `dict[str, float]` | Maps each ticker symbol to its Jan 1, 2026 USD price |
| `crypto_symbols` | `list[str]` | Ordered list of ticker symbols for index-based selection |
| `menu_text` | `str` | Multi-line numbered menu string shown to the user |
| `index` | `int` | Loop counter from `enumerate()` (`0` to `7`) |
| `symbol` | `str` | Current ticker symbol in the `for` loop |
| `selected_index` | `int` | Menu number entered by the user |
| `selected_symbol` | `str` | Ticker symbol corresponding to `selected_index` |
| `baseline_price_usd` | `float` | Jan 1, 2026 price of `selected_symbol` |
| `current_price_usd` | `float` | Current USD price entered by the user |
| `price_increase_usd` | `float` | Difference between current and baseline price |
| `percentage_increase` | `float` | Percentage change relative to the baseline price |

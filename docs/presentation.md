# Presentation Content (PPT Slide Text)

> **Note:** Each slide below contains concise, ready-to-paste bullet points for PowerPoint.

---

## Slide 1: Title Slide
- **Title:** Cryptocurrency Price Change Calculator (`cryptoDashboard`)
- **Subtitle:** Python AAT Project — Department of CSE (Data Science)
- **Institution:** B.M.S. College of Engineering, Bengaluru
- **Team Members:** *[Member 1]*, *[Member 2]*, *[Member 3]*
- **Academic Year:** 2026–2027

---

## Slide 2: Problem Statement & Objective
- **Problem:** Crypto prices change rapidly; manually calculating gains/losses against a past date is slow and error-prone.
- **Objective:**
  - Store **Jan 1, 2026** baseline USD prices for 8 major coins.
  - Let users pick a coin from a simple numbered menu.
  - Accept the current USD price (including decimals).
  - Instantly output **dollar change** and **percentage change**.

---

## Slide 3: Supported Cryptocurrencies (Baseline: Jan 1, 2026)
| Index | Symbol | Baseline Price (USD) |
| :---: | :---: | :---: |
| 0 | BTC | $87,412.91 |
| 1 | ETH | $2,967.07 |
| 2 | BNB | $861.53 |
| 3 | SOL | $124.48 |
| 4 | LTC | $76.77 |
| 5 | XRP | $1.84 |
| 6 | ADA | $0.3312 |
| 7 | DOGE | $0.1172 |

---

## Slide 4: How It Works (User Flow)
1. **Display Menu:** Shows numbered options (`0: BTC` to `7: DOGE`).
2. **Select Coin:** User enters a number (`0`–`7`).
3. **Enter Price:** User inputs current price in USD (e.g., `90000.50`).
4. **View Results:** Program prints dollar increase and percentage increase.

---

## Slide 5: Technical Implementation
- **Data Storage:** Python `dict` (`crypto_prices_jan_2026_usd`) maps ticker → price.
- **Menu Builder:** `list()` + `enumerate()` generates numbered choices dynamically.
- **Type Handling:**
  - `int()` for menu index selection.
  - `float()` for accurate decimal price input (essential for `ADA`, `DOGE`, etc.).
- **Formulas:**
  - `price_increase_usd = current_price_usd - baseline_price_usd`
  - `percentage_increase = (price_increase_usd / baseline_price_usd) * 100`
- **Dependencies:** Pure Python 3.14 (zero external libraries).

---

## Slide 6: Sample Output & Demo
**Input:**
- Selected Currency: `0` (`BTC`)
- Current Price (USD): `90000.50`

**Output:**
- `Increase is: $2587.59`
- `Percentage increase: 2.96%`

---

## Slide 7: Conclusion & Future Scope
- **Conclusion:** Simple, fast, dependency-free CLI tool demonstrating core Python concepts.
- **Future Scope:**
  - Live price fetching via public crypto APIs.
  - Input validation & error handling.
  - Multi-currency support (INR, EUR, USD).

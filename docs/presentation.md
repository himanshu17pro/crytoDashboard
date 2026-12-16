# Presentation Content (10-Slide PPT Text)

> **Note:** Each slide below matches [`CryptoDashboard_Presentation.pptx`](../CryptoDashboard_Presentation.pptx) (**10 slides**).

---

## Slide 1: Title Slide
- **Title:** Cryptocurrency Price Change Calculator (`cryptoDashboard`)
- **Subtitle:** Python AAT Project — Department of CSE (Data Science)
- **Institution:** B.M.S. College of Engineering, Bengaluru (Section: CJ)
- **Under the Guidance of:** Prof. Preranna, Assistant Professor
- **Team Members & USNs:** Chirag .M (`1BM26CD089`), Himanshu (`1BM26CD119`), Gagana m (`1BM26CD165`)
- **Academic Year:** 2026–2027

---

## Slide 2: Introduction, Problem Statement & Objectives
- **Introduction & Problem Statement:**
  - **What It Is:** `cryptoDashboard` is a lightweight Python 3.14 command-line calculator.
  - **High Volatility:** Crypto prices shift every minute; manual gain/loss math is slow & error-prone.
  - **Scale Gap:** Sub-dollar coins (`ADA`, `DOGE`) require exact decimal precision.
  - **Solution:** Menu-driven CLI computing dollar & % change vs. Jan 1, 2026 in 2 inputs.
- **Project Objectives:**
  - **Baseline Storage:** Store Jan 1, 2026 USD prices for 8 major coins in a Python `dict`.
  - **Dynamic Menu:** Generate numbered options (`0`–`7`) so users avoid typing tickers.
  - **Decimal Support:** Parse prices as `float` to handle both `BTC` and sub-dollar coins.
  - **Dual Metrics:** Compute and display dollar (`$`) and percentage (`%`) change to 2 decimals.
  - **Zero Dependencies:** Build cleanly in pure Python with no external libraries.

---

## Slide 3: Features, Functionalities & Supported Coins
- **Key Features & Functionalities:**
  - **Numbered Menu (`0`–`7`):** Dynamically lists all coins without manual symbol entry.
  - **Fast Baseline Lookup:** Maps selected index to symbol and fetches its stored USD value.
  - **Gains & Losses:** Displays positive values for price rises and negative values for drops.
  - **Easy Extensibility:** Adding one dictionary entry automatically updates the CLI menu.
  - **Zero Dependencies:** Runs cleanly in any standard Python 3.14 terminal.
- **Supported Coins (Jan 1, 2026 Baseline):**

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

## Slide 4: Python Concepts Used
- **Variables & Types:** `str`, `int`, `float` — Store ticker strings, menu index integer, and decimal USD prices.
- **Dictionary (`dict`):** `crypto_prices_jan_2026_usd`, `.keys()` — Maps each coin ticker (`'BTC'`) to its Jan 1, 2026 USD baseline.
- **List & Indexing:** `list(...)`, `crypto_symbols[selected_index]` — Stores ordered keys so an integer menu choice maps to a ticker.
- **`for` Loop & `enumerate()`:** `for index, symbol in enumerate(crypto_symbols)` — Unpacks `(index, symbol)` tuples to build the menu dynamically.
- **I/O & Type Casting:** `input()`, `int()`, `float()`, `print()` — Reads terminal input, casts text to `int`/`float`, and prints output.
- **Arithmetic & f-Strings:** `-`, `/`, `*`, `f"...{val:.2f}"` — Computes dollar and percentage change; rounds display to 2 decimals.

---

## Slide 5: Algorithm & Flowchart
- **Algorithm Steps:**
  1. Start the program.
  2. Initialize dictionary with 8 Jan 1, 2026 baseline USD prices.
  3. Extract keys into a list and build numbered menu via `enumerate()`.
  4. Display menu and read integer `selected_index`.
  5. Look up `selected_symbol` and `baseline_price_usd`.
  6. Read `current_price_usd` as `float`.
  7. Compute dollar & percentage change, print (`:.2f`), and Stop.
- **Program Flowchart:** Visual flow from Start → Initialize Price Dictionary → Build Menu Text → Input Menu Index → Lookup Symbol & Baseline → Input Current Price (`float`) → Compute `$` Increase & `%` Change → Print Results (`:.2f`) & Stop.

---

## Slide 6: Implementation: Code Walkthrough (`main.py`)
- **1. Data Storage & Dynamic Menu:**
  - `crypto_prices_jan_2026_usd` maps 8 coin tickers to Jan 1, 2026 USD floats; easy to extend.
  - `crypto_symbols = list(crypto_prices_jan_2026_usd.keys())` + `enumerate()` builds the `0`–`7` menu dynamically with zero hardcoding.
- **2. Lookup, Input & Calculation:**
  - `selected_index = int(input(...))` → `selected_symbol = crypto_symbols[selected_index]` → `baseline_price_usd = crypto_prices_jan_2026_usd[selected_symbol]` (prevents `KeyError`).
  - `current_price_usd = float(input(...))` preserves cents and sub-dollar decimals.
  - Computes `price_increase_usd` and `percentage_increase`, printing both formatted with `:.2f`.

---

## Slide 7: Output & Demonstration: Price Gain Examples
- **Case 1: High-Value Coin Gain (`BTC`):**
  - **Input:** Selected `0` (`BTC`), Current Price = `$90,000.50`
  - **Output:** `Increase is: $2587.59` | `Percentage increase: 2.96%`
- **Case 2: Sub-Dollar Coin Gain (`ADA`):**
  - **Input:** Selected `6` (`ADA`), Current Price = `$0.50`
  - **Output:** `Increase is: $0.17` | `Percentage increase: 50.97%`

---

## Slide 8: Output & Demonstration: Price Drop & Live Demo
- **Case 3: Market Price Drop (`ETH`):**
  - **Input:** Selected `1` (`ETH`), Current Price = `$2,500.00`
  - **Output:** `Increase is: $-467.07` | `Percentage increase: -15.74%`
- **Live Demonstration Workflow:**
  1. Launch Script (`python main.py` in Python 3.14).
  2. Select Asset (`0` for `BTC` through `7` for `DOGE`).
  3. Enter Market Price (decimal USD value).
  4. Instant Verification of dollar and percentage change.
  5. Verified across high-value, sub-dollar, and negative drop inputs.

---

## Slide 9: Conclusion & Future Scope
- **Conclusion:**
  - **Functional Utility:** `cryptoDashboard` delivers instant, accurate price comparisons against Jan 1, 2026 baselines.
  - **Clean Python Design:** Applies dicts, lists, `enumerate()`, `float` casting, and f-string formatting.
  - **Zero Dependencies:** Runs reliably across platforms using standard Python 3.14 alone.
  - **Verified Accuracy:** Tested on gains and losses across high-value and sub-dollar coins.
- **Future Scope:**
  - **Live API Integration:** Fetch real-time market prices via CoinGecko or public REST APIs.
  - **Input Validation:** Add `try/except` blocks and range checks for invalid selections.
  - **Multi-Currency Output:** Support conversion to INR, EUR, and custom historical dates.
  - **Portfolio Dashboard:** Enable multi-coin batch tracking and trend visualization charts.

---

## Slide 10: References & Thank You
- **References:**
  - **[1] Python Software Foundation:** Python 3.14 Documentation — Built-in Types & f-strings (`docs.python.org/3/`).
  - **[2] B.M.S. College of Engineering:** Introduction to Python Programming (IPP) Materials, Dept. of CSE (DS), 2026–2027.
  - **[3] CoinMarketCap Market Data:** Historical Cryptocurrency USD Prices — Jan 1, 2026 Baseline Snapshot.
  - **[4] `cryptoDashboard` Project Docs:** Source code (`main.py`), `docs/documentation.md`, and `docs/report.md`.
- **Thank You:** Questions & Live Application Demonstration

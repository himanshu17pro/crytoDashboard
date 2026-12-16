# Extended Presentation Explanation & Speaker Script (6–7 Minutes Total)

This extended script aligns slide-by-slide with [`CryptoDashboard_Presentation.pptx`](../CryptoDashboard_Presentation.pptx) (**10 slides**). It expands upon [`presentation_explanation.md`](presentation_explanation.md) so the full presentation comfortably lasts **at least 5 minutes** (**~6 min 30 sec – 7 min 00 sec** at a natural ~135 words/minute speaking pace, including the live terminal demonstration).

To move sequentially from **Slide 1 to Slide 10** without flipping slides backward while keeping technical coding topics with the most experienced coder, the speaking order is structured as:
- **1st Speaker — Chirag .M (`1BM26CD089`) (Low Coding Experience):** Slides 1–3 *(Title; Introduction, Problem Statement & Objectives; Features & Supported Coins)* — **~2 min 10 sec**
- **2nd Speaker — Gagana m (`1BM26CD165`) (More Coding Experience):** Slides 4–6 *(Python Concepts Used; Algorithm & Flowchart; Implementation Code Walkthrough)* — **~2 min 15 sec**
- **3rd Speaker — Himanshu (`1BM26CD119`) (Low Coding Experience):** Slides 7–10 *(Price Gain Examples; Price Drop & Live Demo; Conclusion & Future Scope; References & Thank You)* — **~2 min 20 sec** *(including live demo)*

---

## Part 1: Speaker 1 — Chirag .M (`1BM26CD089`) — Project Introduction, Objectives & Coin Dataset
**Time Slot:** `0:00 – 2:10` *(~2 min 10 sec | ~290 spoken words)*  
**Slides Covered:** Slides 1, 2, 3  

### Speaker Script

> **[Slide 1 — Title Slide]**  
> "Good morning respected faculty and classmates. We are students of **Section CJ**, Department of **Computer Science and Engineering (Data Science)** at **B.M.S. College of Engineering**. My name is **Chirag .M**, and along with my teammates **Himanshu** and **Gagana m**, under the guidance of **Prof. Preranna, Assistant Professor**, we are presenting our Python AAT project: **Cryptocurrency Price Change Calculator (`cryptoDashboard`)**.
>
> **[Slide 2 — Introduction, Problem Statement & Objectives]**  
> Let us begin with what our project does and why we built it. **`cryptoDashboard`** is a lightweight Python 3.14 command-line calculator that compares a coin's current USD price against its **January 1, 2026** baseline price.  
> Cryptocurrency markets run continuously and prices shift every minute. Looking up historical prices and calculating dollar and percentage gains manually is slow and prone to errors—especially for sub-dollar coins like Cardano or Dogecoin.  
> On the right are our five core objectives: storing **January 1, 2026** USD baseline prices for **eight major coins** in a Python dictionary; generating a **numbered menu** dynamically from `0` to `7`; accepting **floating-point (`float`)** price inputs for both high-value and sub-dollar coins; displaying both **dollar change** and **percentage change** rounded to two decimal places; and building everything in pure Python with zero external libraries.
>
> **[Slide 3 — Features, Functionalities & Supported Coins]**  
> Slide 3 highlights our key features and dataset. On the left, users get a numbered menu (`0`–`7`), fast key-value lookup, support for both positive gains and negative drops, easy extensibility—adding one dictionary entry updates the menu automatically—and zero external dependencies.  
> On the right is our dataset of **8 supported cryptocurrencies** from January 1, 2026: **BTC** at `$87,412.91`, **ETH** at `$2,967.07`, **BNB** at `$861.53`, **SOL** at `$124.48`, **LTC** at `$76.77`, **XRP** at `$1.84`, **ADA** at `$0.3312`, and **DOGE** at `$0.1172`.  
> Now, **Gagana m** will explain the Python concepts, flowchart, and code."

---

## Part 2: Speaker 3 — Gagana m (`1BM26CD165`) — Python Concepts, Flowchart & Code Implementation
**Time Slot:** `2:10 – 4:25` *(~2 min 15 sec | ~305 spoken words)*  
**Slides Covered:** Slides 4, 5, 6  

### Speaker Script

> **[Slide 4 — Python Concepts Used]**  
> "Thank you, **Chirag .M**. I will walk through the Python concepts and logic implemented in `main.py`, which runs purely on **Python 3.14** without external packages.  
> This slide highlights only the concepts actually used in our code:  
> - **Variables and Primitive Types** (`str`, `int`, and `float`) store ticker names, menu selection index, and decimal USD prices.  
> - A **Dictionary (`dict`)** named `crypto_prices_jan_2026_usd` maps each ticker key to its baseline USD float, and `.keys()` fetches all tickers.  
> - A **List (`list`) and Indexing** let us convert those keys into `crypto_symbols` so numeric index `0` maps to `"BTC"`.  
> - A **`for` loop with `enumerate()`** unpacks `(index, symbol)` tuples to build the menu dynamically.  
> - **Built-in I/O and Type Casting** (`input()`, `int()`, `float()`, `print()`) handle user input and display results.  
> - Finally, **Arithmetic Operators and f-strings** compute the price change and format output to two decimal places using `:.2f`.
>
> **[Slide 5 — Algorithm & Flowchart]**  
> Slide 5 summarizes our algorithm and flowchart. The script starts, initializes the 8-coin dictionary, converts its keys into a list, and builds `menu_text` via `enumerate()`. It displays the menu, reads `selected_index` as an integer, looks up `selected_symbol` from the list and `baseline_price_usd` from the dictionary, reads `current_price_usd` as a float, calculates both dollar and percentage changes, prints the formatted outputs, and stops.
>
> **[Slide 6 — Implementation: Code Walkthrough (`main.py`)]**  
> Slide 6 shows the complete `main.py` implementation side by side.  
> On the left, **Data Storage & Dynamic Menu** stores baseline USD prices in `crypto_prices_jan_2026_usd` and builds `menu_text` dynamically by converting `.keys()` into `crypto_symbols` and looping with `enumerate(crypto_symbols)`—preventing hardcoded numbers or mismatched indices.  
> On the right, **Lookup, Input & Calculation** reads `selected_index` with `int()`, looks up `selected_symbol`, and queries the dictionary with that string key—avoiding a `KeyError` that would happen if we indexed the dictionary with an integer directly. We parse `current_price_usd` with `float()` so sub-dollar coins like `ADA` and `DOGE` retain decimal precision, then compute `price_increase_usd` and `percentage_increase`, printing both with `:.2f` so gains and negative drops display cleanly.  
> Next, **Himanshu** will share our screenshots, live demo, and conclusion."

---

## Part 3: Speaker 2 — Himanshu (`1BM26CD119`) — Output Screenshots, Live Demo & Conclusion
**Time Slot:** `4:25 – 6:45` *(~2 min 20 sec including ~25 sec live demo | ~265 spoken words)*  
**Slides Covered:** Slides 7, 8, 9, 10  

### Speaker Script

> **[Slide 7 — Output & Demonstration: Price Gain Examples]**  
> "Thank you, **Gagana m**. Slide 7 shows two real terminal runs demonstrating price gains across very different coin values.  
> On the left, **Case 1** tests **Bitcoin (`BTC`)**. Selecting `0` and entering **`90000.50`** compares against `$87,412.91` and outputs **`Increase is: $2587.59`** and **`Percentage increase: 2.96%`**.  
> On the right, **Case 2** tests a sub-dollar coin, **Cardano (`ADA`)**. Selecting `6` and entering **`0.50`** compares against `$0.3312` and outputs **`Increase is: $0.17`** and **`Percentage increase: 50.97%`**.
>
> **[Slide 8 — Output & Demonstration: Price Drop & Live Demo]**  
> Slide 8 shows **Case 3**, a price drop for **Ethereum (`ETH`)**. Selecting `1` and entering **`2500.00`**—below `$2,967.07`—correctly outputs negative values: **`Increase is: $-467.07`** and **`Percentage increase: -15.74%`**.  
> Now let me demonstrate the live application in the terminal.  
> *(Pause ~20–25 seconds to run `python main.py` live: e.g., select `0` for BTC and enter `90000.50`, or test a coin suggested by faculty.)*  
> As shown live, the script launches immediately, displays the numbered menu, accepts decimal prices, and prints accurate results in seconds.
>
> **[Slide 9 — Conclusion & Future Scope]**  
> To conclude, **`cryptoDashboard`** is a fast, accurate, dependency-free Python application that calculates dollar and percentage price changes against January 1, 2026 baselines while demonstrating core Python data structures, loops, type casting, and formatting.  
> For future scope, we can integrate live APIs such as CoinGecko for automatic market pricing, add `try/except` validation for invalid menu or numeric inputs, support additional fiat currencies like `INR` and `EUR`, and build multi-coin portfolio tracking with charts.
>
> **[Slide 10 — References & Thank You]**  
> Slide 10 lists our references—the Python 3.14 documentation, BMSCE Introduction to Python Programming course materials, CoinMarketCap January 1, 2026 historical baseline data, and our repository documentation.  
> Thank you for your time and attention. We are happy to answer any questions."

---

## Timing & Participation Summary

| Order | Team Member | Role & Experience Level | Slides Covered | Spoken Words | Time Slot | Duration |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | **Chirag .M** (`1BM26CD089`) | Non-Technical Overview (Low Coding Exp.) | Slides 1–3 | ~290 | `0:00 – 2:10` | ~2m 10s |
| 2 | **Gagana m** (`1BM26CD165`) | Technical Walkthrough (More Coding Exp.) | Slides 4–6 | ~305 | `2:10 – 4:25` | ~2m 15s |
| 3 | **Himanshu** (`1BM26CD119`) | Demo, Screenshots & Wrap-Up (Low Coding Exp.) | Slides 7–10 | ~265 + Demo | `4:25 – 6:45` | ~2m 20s |
| **Total** | **All 3 Members** | **Full Team Participation** | **10 Slides** | **~860 + Live Demo** | **`0:00 – 6:45`** | **~6m 45s** |

---

## Live Demonstration Quick Reference (For Slide 8)

Run inside the project root (`/p/code/cryptoDashboard`):
```bash
python main.py
```

Recommended live test inputs during Q&A / demo:
1. **BTC Gain:** Enter `0`, then `90000.50` -> Outputs `$2587.59` and `2.96%`
2. **ADA Sub-Dollar Gain:** Enter `6`, then `0.50` -> Outputs `$0.17` and `50.97%`
3. **ETH Price Drop:** Enter `1`, then `2500.00` -> Outputs `$-467.07` and `-15.74%`

---

## All-Team Understanding & Viva Q&A Prep

Every team member should be comfortable answering these common viva questions:

1. **Why did you store baseline prices in a dictionary instead of separate variables?**  
   A dictionary (`crypto_prices_jan_2026_usd`) links each ticker symbol directly to its USD price in one place, so adding a new coin automatically updates the menu without rewriting lookup code.
2. **Why do you create `crypto_symbols = list(crypto_prices_jan_2026_usd.keys())`?**  
   Dictionaries are looked up by string keys (like `"BTC"`), not numeric positions like `0`. Converting keys to a list lets the user type a simple number (`0`–`7`), which maps to the ticker string first and then fetches the price.
3. **What does `enumerate()` do?**  
   `enumerate()` loops through `crypto_symbols` and gives both the position number (`0, 1, 2...`) and the coin symbol (`"BTC", "ETH"...`) at the same time to build the menu.
4. **Why do you use `float()` instead of `int()` for `current_price_usd`?**  
   Several coins (`ADA` at `$0.3312`, `DOGE` at `$0.1172`, `XRP` at `$1.84`) and cents on `BTC` require decimal precision. `int()` would reject or lose decimals.
5. **What happens if the current price is lower than the Jan 1, 2026 price?**  
   `current_price_usd - baseline_price_usd` becomes negative, so the program prints a negative dollar change and negative percentage (for example, `$-467.07` and `-15.74%` for ETH at `$2,500.00`).
6. **What happens if someone types an out-of-range index like `9` or letters instead of numbers?**  
   Right now, the minimal prototype assumes valid menu input (`0`–`7`) and raises an `IndexError` or `ValueError`; adding `try/except` and range checks is listed in our Future Scope.

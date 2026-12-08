# Extended Presentation Explanation & Speaker Script (7–8 Minutes Total)

This extended script aligns slide-by-slide with [`CryptoDashboard_Presentation.pptx`](../CryptoDashboard_Presentation.pptx) (**14 slides**). It expands upon the original [`presentation_explanation.md`](presentation_explanation.md) so the full presentation comfortably lasts **at least 5 minutes** (**~7 min 45 sec – 8 min 10 sec** at a natural ~135 words/minute speaking pace, including the live terminal demonstration).

To move sequentially from **Slide 1 to Slide 14** without flipping slides backward while keeping technical coding topics with the most experienced coder, the speaking order is structured as:
- **1st Speaker — Team Member 1 (Low Coding Experience):** Slides 1–5 *(Title, Outline, Introduction, Objectives, Features & Supported Coins)* — **~2 min 45 sec**
- **2nd Speaker — Team Member 3 (More Coding Experience):** Slides 6–9 *(Python Concepts, Algorithm & Flowchart, Implementation Snippets)* — **~2 min 40 sec**
- **3rd Speaker — Team Member 2 (Low Coding Experience):** Slides 10–14 *(Screenshots, Live Application Demo, Conclusion & Future Scope, References, Thank You)* — **~2 min 45 sec** *(including live demo)*

---

## Part 1: Team Member 1 — Project Introduction, Objectives & Coin Dataset
**Time Slot:** `0:00 – 2:45` *(~2 min 45 sec | 372 spoken words)*  
**Slides Covered:** Slides 1, 2, 3, 4, 5  

### Speaker Script

> **[Slide 1 — Title Slide]**  
> "Good morning respected faculty and classmates. We are students of **Section CJ/CK**, Department of **Computer Science and Engineering (Data Science)** at **B.M.S. College of Engineering**. My name is **[Member 1 Name]**, and along with my teammates **[Member 3 Name]** and **[Member 2 Name]**, under the guidance of **Prerana B, Assistant Professor**, we are presenting our Python AAT project: **Cryptocurrency Price Change Calculator (`cryptoDashboard`)**.
>
> **[Slide 2 — Outline]**  
> Our presentation covers nine sections: Introduction and Problem Statement, Objectives, Features and Supported Coins, Python Concepts Used, Algorithm and Flowchart, Implementation, Output and Live Demonstration, Conclusion and Future Scope, and References.
>
> **[Slide 3 — Introduction & Problem Statement]**  
> Let us begin with what our project does. **`cryptoDashboard`** is a lightweight Python 3.14 command-line calculator that compares a coin's current USD price against its **January 1, 2026** baseline price.  
> Cryptocurrency markets run continuously and prices shift every minute. Checking historical prices and calculating dollar and percentage gains manually is slow and prone to errors—especially for sub-dollar coins like Cardano or Dogecoin. Our tool automates this calculation in two simple inputs.
>
> **[Slide 4 — Objectives]**  
> Our project focuses on five main objectives:  
> First, storing **January 1, 2026** USD baseline prices for **eight major coins** inside a Python dictionary.  
> Second, generating a **numbered menu** dynamically from `0` to `7` so users never have to type ticker symbols manually.  
> Third, accepting **floating-point (`float`)** price inputs so both high-value coins and fractional-cent coins work accurately.  
> Fourth, displaying both **dollar change** and **percentage change** rounded to two decimal places.  
> And fifth, building everything using pure Python with zero external libraries.
>
> **[Slide 5 — Features, Functionalities & Supported Coins]**  
> On the left are our key features: dynamic menu numbering, fast key-value lookup, support for both positive gains and negative drops, and easy extensibility—adding one dictionary entry updates the menu automatically.  
> On the right is our dataset of **8 supported cryptocurrencies** from January 1, 2026: **BTC** at `$87,412.91`, **ETH** at `$2,967.07`, **BNB** at `$861.53`, **SOL** at `$124.48`, **LTC** at `$76.77`, **XRP** at `$1.84`, **ADA** at `$0.3312`, and **DOGE** at `$0.1172`.  
> Now, **[Member 3 Name]** will explain the Python concepts, flowchart, and code."

---

## Part 2: Team Member 3 — Python Concepts, Flowchart & Code Implementation
**Time Slot:** `2:45 – 5:25` *(~2 min 40 sec | 365 spoken words)*  
**Slides Covered:** Slides 6, 7, 8, 9  

### Speaker Script

> **[Slide 6 — Python Concepts Used]**  
> "Thank you, **[Member 1 Name]**. I will walk through the Python concepts and logic implemented in `main.py`, which runs purely on **Python 3.14** without external packages.  
> This slide highlights only the concepts actually used in our code:  
> - **Variables and Primitive Types** (`str`, `int`, and `float`) store ticker names, menu selection index, and decimal USD prices.  
> - A **Dictionary (`dict`)** named `crypto_prices_jan_2026_usd` maps each ticker key to its baseline USD float, and `.keys()` fetches all tickers.  
> - A **List (`list`) and Indexing** let us convert those keys into `crypto_symbols` so numeric index `0` maps to `"BTC"`.  
> - A **`for` loop with `enumerate()`** unpacks `(index, symbol)` tuples to build the menu dynamically.  
> - **Built-in I/O and Type Casting** (`input()`, `int()`, `float()`, `print()`) handle user input and display results.  
> - Finally, **Arithmetic Operators and f-strings** compute the price change and format output to two decimal places using `:.2f`.
>
> **[Slide 7 — Algorithm & Flowchart]**  
> Slide 7 summarizes our algorithm and flowchart. The script starts, initializes the 8-coin dictionary, converts its keys into a list, and builds `menu_text` via `enumerate()`. It displays the menu, reads `selected_index` as an integer, looks up `selected_symbol` from the list and `baseline_price_usd` from the dictionary, reads `current_price_usd` as a float, calculates both dollar and percentage changes, prints the formatted outputs, and stops.
>
> **[Slide 8 — Implementation: Data Storage & Dynamic Menu]**  
> Slide 8 shows our first two key code snippets. **Snippet 1** stores baseline USD prices in `crypto_prices_jan_2026_usd`, giving fast lookups and clean extensibility. **Snippet 2** builds the menu dynamically by converting `.keys()` into `crypto_symbols` and looping with `enumerate(crypto_symbols)`—preventing hardcoded numbers or mismatched indices.
>
> **[Slide 9 — Implementation: Lookup, Input & Calculation]**  
> Slide 9 presents the lookup and math snippets. In **Snippet 3**, we read `selected_index` with `int()`, look up `selected_symbol`, and then query the dictionary with that string key—avoiding a `KeyError` that would happen if we indexed the dictionary with an integer directly. We parse `current_price_usd` with `float()` so sub-dollar coins like `ADA` and `DOGE` retain decimal precision.  
> In **Snippet 4**, we compute `price_increase_usd` and `percentage_increase`, printing both with `:.2f` so gains and negative drops display cleanly.  
> Next, **[Member 2 Name]** will share our screenshots, live demo, and conclusion."

---

## Part 3: Team Member 2 — Output Screenshots, Live Demo & Conclusion
**Time Slot:** `5:25 – 8:10` *(~2 min 45 sec including ~25 sec live demo | 318 spoken words)*  
**Slides Covered:** Slides 10, 11, 12, 13, 14  

### Speaker Script

> **[Slide 10 — Output & Demonstration: Price Gain Examples]**  
> "Thank you, **[Member 3 Name]**. Slide 10 shows two real terminal runs demonstrating price gains across very different coin values.  
> On the left, **Case 1** tests **Bitcoin (`BTC`)**. Selecting `0` and entering **`90000.50`** compares against `$87,412.91` and outputs **`Increase is: $2587.59`** and **`Percentage increase: 2.96%`**.  
> On the right, **Case 2** tests a sub-dollar coin, **Cardano (`ADA`)**. Selecting `6` and entering **`0.50`** compares against `$0.3312` and outputs **`Increase is: $0.17`** and **`Percentage increase: 50.97%`**.
>
> **[Slide 11 — Output & Demonstration: Price Drop & Live Demo]**  
> Slide 11 shows **Case 3**, a price drop for **Ethereum (`ETH`)**. Selecting `1` and entering **`2500.00`**—below `$2,967.07`—correctly outputs negative values: **`Increase is: $-467.07`** and **`Percentage increase: -15.74%`**.  
> Now let me demonstrate the live application in the terminal.  
> *(Pause ~20–25 seconds to run `python main.py` live: e.g., select `0` for BTC and enter `90000.50`, or test a coin suggested by faculty.)*  
> As shown live, the script launches immediately, displays the numbered menu, accepts decimal prices, and prints accurate results in seconds.
>
> **[Slide 12 — Conclusion & Future Scope]**  
> To conclude, **`cryptoDashboard`** is a fast, accurate, dependency-free Python application that calculates dollar and percentage price changes against January 1, 2026 baselines while demonstrating core Python data structures, loops, type casting, and formatting.  
> For future scope, we can integrate live APIs such as CoinGecko for automatic market pricing, add `try/except` validation for invalid menu or numeric inputs, support additional fiat currencies like `INR` and `EUR`, and build multi-coin portfolio tracking with charts.
>
> **[Slide 13 — References]**  
> Slide 13 lists our references: the Python 3.14 documentation, BMSCE Introduction to Python Programming course materials, CoinMarketCap January 1, 2026 historical baseline data, and our repository documentation.
>
> **[Slide 14 — Thank You]**  
> Thank you for your time and attention. We are happy to answer your questions."

---

## Timing & Participation Summary

| Order | Team Member | Role & Experience Level | Slides Covered | Spoken Words | Time Slot | Duration |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | **Member 1** | Non-Technical Overview (Low Coding Exp.) | Slides 1–5 | 372 | `0:00 – 2:45` | ~2m 45s |
| 2 | **Member 3** | Technical Walkthrough (More Coding Exp.) | Slides 6–9 | 365 | `2:45 – 5:25` | ~2m 40s |
| 3 | **Member 2** | Demo, Screenshots & Wrap-Up (Low Coding Exp.) | Slides 10–14 | 318 + Demo | `5:25 – 8:10` | ~2m 45s |
| **Total** | **All 3 Members** | **Full Team Participation** | **14 Slides** | **1,055 + Live Demo** | **`0:00 – 8:10`** | **~8m 10s** |

---

## Live Demonstration Quick Reference (For Slide 11)

Run inside the project root (`/p/code/cryptoDashboard`):
```bash
python main.py
```

Recommended live test inputs during Q&A / demo:
1. **BTC Gain:** Enter `0`, then `90000.50` -> Outputs `$2587.59` and `2.96%`
2. **ADA Sub-Dollar Gain:** Enter `6`, then `0.50` -> Outputs `$0.17` and `50.97%`
3. **ETH Price Drop:** Enter `1`, then `2500.00` -> Outputs `$-467.07` and `-15.74%`

---

## All-Team Understanding & Viva Q&A Prep (Instruction 6)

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

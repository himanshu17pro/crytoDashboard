# Presentation Explanation & Speaker Script (5 Minutes Total)

This guide divides the 5-minute presentation equally among **3 team members** (**~1 minute 40 seconds per person**):
- **Speaker 1 (Low Coding Experience):** Introduction, Problem Statement, and Supported Coins
- **Speaker 2 (Low Coding Experience):** User Experience, Sample Demo, Conclusion & Future Scope
- **Speaker 3 (More Coding Experience):** Technical Walkthrough, Key Bug Fixes, and Code Logic

---

## Section 1: Speaker 1 — Introduction & Project Overview
**Time:** `0:00 – 1:40` *(~1 min 40 sec)*  
**Slides Covered:** Slide 1 (Title), Slide 2 (Problem Statement & Objective), Slide 3 (Supported Cryptocurrencies)  
**Focus:** Non-technical overview of what the project does and why it is useful.

### Speaker Script
> "Good morning everyone. Today our team is presenting our Python AAT project, **CryptoDashboard — a Cryptocurrency Price Change Calculator**.
>
> *(Slide 2)* Let's start with the problem we wanted to solve. Cryptocurrency prices change every single minute. If someone bought or tracked a coin on **January 1, 2026**, and wants to know how much it has grown or dropped today, they usually have to look up the old price, open a calculator, subtract the numbers, and then manually figure out the percentage. That is repetitive and easy to get wrong.
>
> Our goal was to build a simple, fast tool where all of that happens automatically in just two steps.
>
> *(Slide 3)* Inside our program, we have saved the **January 1, 2026** starting prices in US Dollars for **8 major cryptocurrencies**: Bitcoin (`BTC` at $87,412.91), Ethereum (`ETH`), Binance Coin (`BNB`), Solana (`SOL`), Litecoin (`LTC`), Ripple (`XRP`), Cardano (`ADA`), and Dogecoin (`DOGE`).
>
> Whether a coin costs tens of thousands of dollars like Bitcoin, or just a few cents like Dogecoin, our tool can compare its current value against that starting date in seconds. Now, I'll hand it over to **[Speaker 2 Name]** to walk through how a user interacts with the program."

---

## Section 2: Speaker 2 — User Flow, Sample Output & Conclusion
**Time:** `1:40 – 3:20` *(~1 min 40 sec)*  
**Slides Covered:** Slide 4 (How It Works), Slide 6 (Sample Output), Slide 7 (Conclusion & Future Scope)  
**Focus:** Practical usage, real example, and wrap-up (no deep coding jargon).

### Speaker Script
> "Thank you, **[Speaker 1 Name]**. Now let's look at how someone actually uses our application.
>
> *(Slide 4)* We designed the program to be as beginner-friendly as possible. When you run it, you don't even have to remember or type currency codes like `BTC` or `DOGE`. Instead, the screen shows a simple numbered list from `0` to `7`.
>
> In **Step 1**, the user just types the number for the coin they want to check—for example, `0` for Bitcoin.  
> In **Step 2**, the program asks for today's price in US Dollars.  
> In **Step 3**, it immediately prints out two clear answers: the exact **dollar increase** (or decrease) and the **percentage change**.
>
> *(Slide 6)* Here is a real example. Suppose a user selects `0` for Bitcoin and enters today's price as **$90,000.50**. Since Bitcoin was **$87,412.91** on January 1, 2026, our program instantly outputs:  
> - **Increase is: $2,587.59**  
> - **Percentage increase: 2.96%**
>
> *(Slide 7)* To wrap up the user side: this tool runs cleanly in any terminal without needing any extra downloads or internet setup. In the future, we can expand it to fetch live prices automatically from the internet and support other currencies like Indian Rupees.
>
> Next, **[Speaker 3 Name]** will explain the Python code behind how all of this works."

---

## Section 3: Speaker 3 — Technical Implementation & Code Walkthrough
**Time:** `3:20 – 5:00` *(~1 min 40 sec)*  
**Slides Covered:** Slide 5 (Technical Implementation) *(and quick reference to `main.py`)*  
**Focus:** Data structures, Python built-ins, type handling, formulas, and key fixes.

### Speaker Script
> "Thanks, **[Speaker 2 Name]**. I'll briefly walk through the technical design of `main.py`.
>
> *(Slide 5)* The entire project runs on **pure Python 3.14** with zero external dependencies. At the top of `main.py`, we store our reference data in a Python **dictionary** called `crypto_prices_jan_2026_usd`, mapping each ticker string like `'BTC'` to its floating-point USD price.
>
> To build the menu dynamically without hardcoding numbers, we extract the dictionary keys into a list called `crypto_symbols` and loop through it using **`enumerate()`**. That pairs each index `0` through `7` with its symbol.
>
> When the user enters `selected_index`, we convert it with `int()` and look up the ticker symbol using **list indexing** (`crypto_symbols[selected_index]`), then fetch `baseline_price_usd` from the dictionary. A key detail here is that we avoided indexing the dictionary directly with the integer, which would cause a `KeyError`.
>
> For the current price, we use **`float()`** instead of `int()` so users can enter decimal values—this is essential for coins like `ADA` ($0.3312) and `DOGE` ($0.1172), as well as cents on `BTC`.
>
> Finally, we compute `price_increase_usd` by subtracting the baseline from the current price, and `percentage_increase` as `(price_increase_usd / baseline_price_usd) * 100`. Both values are formatted to two decimal places using Python **f-strings** (`:.2f`).
>
> That completes our presentation. Thank you, and we are happy to take any questions!"

---

## Quick Pacing Checklist
| Speaker | Role | Time Slot | Duration |
| :--- | :--- | :---: | :---: |
| **Speaker 1** | Problem, Objective, Coin List | `0:00 – 1:40` | 1m 40s |
| **Speaker 2** | User Flow, Demo Output, Conclusion | `1:40 – 3:20` | 1m 40s |
| **Speaker 3** | Dict/List Lookup, `enumerate`, `float`, Formulas | `3:20 – 5:00` | 1m 40s |
| **Total** | | **`0:00 – 5:00`** | **5m 00s** |

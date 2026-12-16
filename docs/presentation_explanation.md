# Presentation Explanation & Speaker Script (5 Minutes Total)

This guide aligns with [`CryptoDashboard_Presentation.pptx`](../CryptoDashboard_Presentation.pptx) (**10 slides**) and divides the 5-minute presentation equally among **3 team members** (**~1 minute 40 seconds per person**):
- **1st Speaker — CHIRAG .M (`1BM26CD089`) (Low Coding Experience):** Slides 1–3 *(Title; Introduction, Problem Statement & Objectives; Features & Supported Coins)*
- **2nd Speaker — Gagana m (`1BM26CD165`) (More Coding Experience):** Slides 4–6 *(Python Concepts Used; Algorithm & Flowchart; Implementation Code Walkthrough)*
- **3rd Speaker — Himanshu (`1BM26CD119`) (Low Coding Experience):** Slides 7–10 *(Price Gain Examples; Price Drop & Live Demo; Conclusion & Future Scope; References & Thank You)*

---

## Section 1: Speaker 1 — CHIRAG .M (`1BM26CD089`) — Introduction, Objectives & Coin Dataset
**Time:** `0:00 – 1:40` *(~1 min 40 sec)*  
**Slides Covered:** Slides 1, 2, 3  
**Focus:** Non-technical overview of what the project does, its objectives, and supported coins.

### Speaker Script
> "Good morning everyone. Today our team is presenting our Python AAT project, **CryptoDashboard — a Cryptocurrency Price Change Calculator**.
>
> *(Slide 2)* Let's start with the problem we wanted to solve. Cryptocurrency prices change every single minute. If someone bought or tracked a coin on **January 1, 2026**, and wants to know how much it has grown or dropped today, they usually have to look up the old price, open a calculator, subtract the numbers, and then manually figure out the percentage. That is repetitive and easy to get wrong.
>
> Our objective was to build a simple, fast, dependency-free Python tool that stores January 1, 2026 baseline prices, provides a numbered menu, accepts decimal prices, and outputs both dollar and percentage changes in just two steps.
>
> *(Slide 3)* Inside our program, we have saved the **January 1, 2026** starting prices in US Dollars for **8 major cryptocurrencies**: Bitcoin (`BTC` at $87,412.91), Ethereum (`ETH`), Binance Coin (`BNB`), Solana (`SOL`), Litecoin (`LTC`), Ripple (`XRP`), Cardano (`ADA`), and Dogecoin (`DOGE`).
>
> Whether a coin costs tens of thousands of dollars like Bitcoin, or just a few cents like Dogecoin, our tool can compare its current value against that starting date in seconds. Now, I'll hand it over to **Gagana m** to explain the Python concepts and code."

---

## Section 2: Speaker 3 — Gagana m (`1BM26CD165`) — Python Concepts, Flowchart & Code Walkthrough
**Time:** `1:40 – 3:20` *(~1 min 40 sec)*  
**Slides Covered:** Slides 4, 5, 6 *(with reference to `main.py`)*  
**Focus:** Data structures, Python built-ins, algorithm flow, type handling, and formulas.

### Speaker Script
> "Thanks, **CHIRAG .M**. I'll briefly walk through the technical design of `main.py`.
>
> *(Slide 4)* The entire project runs on **pure Python 3.14** with zero external dependencies, using core concepts: primitive types (`str`, `int`, `float`), a dictionary, a list, a `for` loop with `enumerate()`, built-in I/O (`input()`, `print()`), arithmetic operators, and f-strings.
>
> *(Slide 5)* Our algorithm initializes the 8-coin dictionary, builds the numbered menu, reads the user's integer selection, looks up the ticker and baseline price, reads the current price as a `float`, computes both changes, and prints them to two decimal places.
>
> *(Slide 6)* Looking at the code, `crypto_prices_jan_2026_usd` maps each ticker string to its USD price. We convert `.keys()` into `crypto_symbols` and loop with `enumerate()` to generate the `0`–`7` menu dynamically. After reading `selected_index` with `int()`, we look up `selected_symbol` from the list first and then fetch `baseline_price_usd` from the dictionary—preventing a `KeyError`. Using `float()` for `current_price_usd` preserves decimals for coins like `ADA` and `DOGE`, and `:.2f` formats both gains and negative drops cleanly.
>
> Next, **Himanshu** will show sample outputs, our live demo, and the conclusion."

---

## Section 3: Speaker 2 — Himanshu (`1BM26CD119`) — Output Examples, Live Demo & Conclusion
**Time:** `3:20 – 5:00` *(~1 min 40 sec)*  
**Slides Covered:** Slides 7, 8, 9, 10  
**Focus:** Real output examples, live terminal demo, conclusion, future scope, and wrap-up.

### Speaker Script
> "Thank you, **Gagana m**. Now let's look at the program in action.
>
> *(Slide 7)* Here are two gain examples. Selecting `0` for Bitcoin and entering **$90,000.50** outputs **`Increase is: $2587.59`** and **`Percentage increase: 2.96%`**. For a sub-dollar coin like Cardano (`ADA`, index `6`) at **$0.50**, it outputs **`Increase is: $0.17`** and **`Percentage increase: 50.97%`**.
>
> *(Slide 8)* It also handles price drops accurately: selecting `1` for Ethereum at **$2,500.00** outputs **`Increase is: $-467.07`** and **`Percentage increase: -15.74%`**. *(Brief live run of `python main.py` in the terminal.)*
>
> *(Slide 9)* To conclude, `cryptoDashboard` is a fast, accurate, dependency-free CLI tool. In the future, we can add live CoinGecko API pricing, `try/except` input validation, multi-currency support (`INR`, `EUR`), and portfolio charts.
>
> *(Slide 10)* Here are our references, including the Python 3.14 documentation and CoinMarketCap baseline data. Thank you for your attention—we are happy to take any questions!"

---

## Quick Pacing Checklist
| Order | Speaker | Role | Slides Covered | Time Slot | Duration |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | **CHIRAG .M** (`1BM26CD089`) | Intro, Objectives, Coin List | Slides 1–3 | `0:00 – 1:40` | 1m 40s |
| 2 | **Gagana m** (`1BM26CD165`) | Python Concepts, Flowchart, Code | Slides 4–6 | `1:40 – 3:20` | 1m 40s |
| 3 | **Himanshu** (`1BM26CD119`) | Outputs, Live Demo, Conclusion & Refs | Slides 7–10 | `3:20 – 5:00` | 1m 40s |
| **Total** | **All 3 Members** | **10 Slides** | **`0:00 – 5:00`** | **5m 00s** |

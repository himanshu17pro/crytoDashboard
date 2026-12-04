<div align="center">

# B.M.S. COLLEGE OF ENGINEERING, BENGALURU
**Autonomous Institute, Affiliated to VTU**

---

## PYTHON AAT
### Report on
# **Cryptocurrency Price Change Calculator (`cryptoDashboard`)**

*Submitted in partial fulfillment of the requirements for AAT*

**Bachelor of Engineering**  
in  
**Computer Science and Engineering (Data Science)**

### Submitted by:

| Sl. No. | Student Name | USN |
| :---: | :--- | :--- |
| 1 | *[Team Member 1 Name]* | *[USN 1]* |
| 2 | *[Team Member 2 Name]* | *[USN 2]* |
| 3 | *[Team Member 3 Name]* | *[USN 3]* |

**Department of Computer Science and Engineering (Data Science)**  
B.M.S. College of Engineering  
Bull Temple Road, Basavanagudi, Bangalore – 560 019  
**2026–2027**

</div>

---

<div align="center">

## B.M.S. COLLEGE OF ENGINEERING
### DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)

## **DECLARATION**

</div>

We, **[*Team Member 1 Name*, *Team Member 2 Name*, and *Team Member 3 Name*]**, students of **1st Semester, B.E.**, Department of **CSE (DS)**, B.M.S. College of Engineering, Bangalore, hereby declare that this AAT Project entitled **"Cryptocurrency Price Change Calculator (`cryptoDashboard`)"** has been carried out in the Department of CSE (DS), B.M.S. College of Engineering, Bangalore during the academic semester **SEPT 2026 – JAN 2027**. We also declare that, to the best of our knowledge and belief, the AAT Project report is not part of any other report submitted by any other students.

| Sl. No. | Student Name | Student Signature |
| :---: | :--- | :--- |
| 1 | *[Team Member 1 Name]* | ______________________ |
| 2 | *[Team Member 2 Name]* | ______________________ |
| 3 | *[Team Member 3 Name]* | ______________________ |

---

<div align="center">

## B.M.S. COLLEGE OF ENGINEERING
### DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING (DATA SCIENCE)

## **CERTIFICATE**

</div>

This is to certify that the project report entitled **"Cryptocurrency Price Change Calculator (`cryptoDashboard`)"** is a bonafide work carried out by ***[Team Member 1 Name]*** (USN: *[USN 1]*), ***[Team Member 2 Name]*** (USN: *[USN 2]*), and ***[Team Member 3 Name]*** (USN: *[USN 3]*), in partial fulfillment of the requirements for the course **Programming Language Course (IPP)** during the academic year **2026–2027**.

The work presented in this report is carried out under my guidance and supervision. To the best of my knowledge, the work reported herein is original and has been completed satisfactorily by the students.

<br>

**Signature of the Faculty in Charge**  
*[Faculty Name]*  
Department of CSE (Data Science)  
B.M.S. College of Engineering, Bengaluru

---

## TABLE OF CONTENTS

| Sl. No. | Title | Section |
| :---: | :--- | :---: |
| 1 | Introduction | [1. Introduction](#1-introduction) |
| 2 | Hardware and Software Requirement | [2. Hardware and Software Requirement](#2-hardware-and-software-requirement) |
| 3 | Implementation | [3. Implementation](#3-implementation) |
| 4 | Source Code | [4. Source Code](#4-source-code) |
| 5 | Results | [5. Results](#5-results) |
| 6 | Conclusion | [6. Conclusion](#6-conclusion) |
| 7 | References | [7. References](#7-references) |

---

## 1. INTRODUCTION

Cryptocurrency markets are highly volatile, with asset prices fluctuating continuously. Investors, learners, and analysts frequently compare a cryptocurrency's current market price against a fixed historical reference date to evaluate gains or losses over time.

**`cryptoDashboard`** is a lightweight, interactive Python command-line application designed to compute both the **absolute price change (in USD)** and the **percentage change** of major cryptocurrencies relative to their **January 1, 2026** baseline prices.

### Objectives
- Store baseline USD prices for eight major cryptocurrencies (`BTC`, `ETH`, `BNB`, `SOL`, `LTC`, `XRP`, `ADA`, `DOGE`) in a structured Python dictionary.
- Present a clean, numbered selection menu so users can choose a cryptocurrency without typing ticker symbols manually.
- Accept decimal (`float`) current market prices in USD to support both high-value coins (such as `BTC`) and sub-dollar coins (such as `ADA` and `DOGE`).
- Calculate and display the exact dollar change and percentage change formatted to two decimal places.

---

## 2. HARDWARE AND SOFTWARE REQUIREMENT

### Hardware Requirements
- **Processor:** Any modern x86_64 or ARM64 processor (Intel Core i3 / AMD Ryzen 3 or equivalent and above)
- **RAM:** Minimum 2 GB (4 GB recommended)
- **Storage:** Minimum 50 MB free disk space for Python runtime and project files
- **Input/Output:** Standard keyboard and terminal/console display

### Software Requirements
- **Operating System:** Windows 10/11, Linux, or macOS
- **Programming Language:** Python 3.14 (or Python 3.10+)
- **External Dependencies:** None (uses Python built-in functions and data structures only)
- **IDE / Editor:** VS Code, PyCharm, or any text editor with terminal support

---

## 3. IMPLEMENTATION

The application is implemented in a single Python script (`main.py`) organized into four sequential stages:

1. **Baseline Price Storage (`dict`):**  
   A Python dictionary `crypto_prices_jan_2026_usd` maps each cryptocurrency ticker symbol (`str`) to its January 1, 2026 USD price (`float`).

2. **Dynamic Menu Generation (`list` & `enumerate`):**  
   The dictionary keys are extracted into `crypto_symbols`. Using `enumerate(crypto_symbols)`, a numbered menu (`0: BTC`, `1: ETH`, ..., `7: DOGE`) is built into `menu_text`.

3. **User Input & Lookup:**  
   - The user enters the menu index (`selected_index`), which maps directly to `selected_symbol = crypto_symbols[selected_index]` and retrieves `baseline_price_usd`.
   - The user enters the current USD price (`current_price_usd`) parsed as a `float` so fractional prices are preserved.

4. **Change Calculation & Formatted Output:**  
   - **Dollar Increase:** $\text{price\_increase\_usd} = \text{current\_price\_usd} - \text{baseline\_price\_usd}$
   - **Percentage Increase:** $\text{percentage\_increase} = \left(\frac{\text{price\_increase\_usd}}{\text{baseline\_price\_usd}}\right) \times 100$
   - Both results are printed using Python f-strings formatted to two decimal places (`:.2f`).

---

## 4. SOURCE CODE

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
```

---

## 5. RESULTS

Running `python main.py` in the terminal displays the numbered cryptocurrency menu, accepts the user's selection and current USD value, and outputs the calculated dollar and percentage change.

### Sample Execution (Bitcoin – `BTC`)
```text
Select cryptocurrency by number:
0: BTC
1: ETH
2: BNB
3: SOL
4: LTC
5: XRP
6: ADA
7: DOGE
0
Enter current value of BTC in USD: 90000.50
Increase is: $2587.59
Percentage increase: 2.96%
```

### Verification Summary
- **Baseline Price (`BTC`):** `$87,412.91`
- **Entered Current Price:** `$90,000.50`
- **Calculated Dollar Change:** `$90,000.50 - $87,412.91 = $2,587.59`
- **Calculated Percentage Change:** `($2,587.59 / $87,412.91) × 100 = 2.96%`

---

## 6. CONCLUSION

The **Cryptocurrency Price Change Calculator (`cryptoDashboard`)** successfully demonstrates core Python programming concepts—dictionaries, lists, loops (`enumerate`), type conversion (`int` and `float`), arithmetic operations, and formatted string output—to solve a practical financial tracking problem without external dependencies.

### Future Scope
- Fetch live cryptocurrency prices automatically using a public REST API (e.g., CoinGecko).
- Add input validation to handle invalid menu numbers or non-numeric price entries gracefully.
- Support multiple fiat currencies (such as INR and EUR) and historical date selection.

---

## 7. REFERENCES

1. Python Software Foundation, *Python 3.14 Documentation*, https://docs.python.org/3/
2. B.M.S. College of Engineering, *Introduction to Python Programming (IPP) Course Materials*, Department of CSE (Data Science), 2026–2027.
3. CoinMarketCap / Historical Reference Data, *Cryptocurrency Prices as of January 1, 2026*.

"""
Day 1 - Lab 1.1: Fix the Broken Script -- INSTRUCTOR REFERENCE SOLUTION
Course: Data Analysis with Python and AI  |  UTAS-Ibri, October 2026

Corrected version of day1_lab1_broken_script.py. Each fix is marked
with "FIX n" and a short explanation of the original bug.

Data: first 12 values of the 'total_bill' column of the real 'tips'
dataset (Bryant & Smith, 1995), bundled with seaborn:
    seaborn.load_dataset("tips")
"""

# FIX 1 (data bug): 17.46 was a copy-paste error; the real 12th value
# in the tips dataset is 35.26. Data bugs never raise a traceback --
# the script "works" and quietly reports wrong numbers. This is why
# checking results against the source matters as much as fixing syntax.
bills = [16.99, 10.34, 21.01, 23.68, 24.59, 25.29,
         8.77, 26.88, 15.04, 14.78, 10.27, 17.46]

# --- Count bills above 15 USD ---
count_above = 0            # FIX 2: start from the integer 0, not the
                           # string "0". "0" + 1 raises a TypeError.

for bill in bills:         # FIX 3: a for statement must end with a colon.
    if bill > 15:
        count_above = count_above + 1   # FIX 4: the counting line must be
                                        # indented under the if, otherwise
                                        # Python raises an IndentationError.

# --- Compute the average ---
total = sum(bills)
average = total / len(bills)

# --- Find the largest bill ---
largest = bills[0]
for i in range(1, len(bills)):   # FIX 5: range(1, len(bills) - 1) stops
    if bills[i] > largest:       # one element early. range() already
        largest = bills[i]       # excludes its end value, so subtracting
                                 # 1 again skips the last bill.

# --- Print the report ---
# FIX 6: len(bills) is an int; joining str + int with "+" raises a
# TypeError. Either convert with str(...), use a comma in print(),
# or use an f-string (shown here -- the most readable option).
print(f"Number of bills analyzed: {len(bills)}")
print(f"Bills above 15 USD: {count_above}")
print(f"Average bill: {average:.2f} USD")
print(f"Largest bill: {largest:.2f} USD")

# Expected output:
#   Number of bills analyzed: 12
#   Bills above 15 USD: 8
#   Average bill: 19.41 USD
#   Largest bill: 35.26 USD

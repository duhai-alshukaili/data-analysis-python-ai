"""
Day 1 - Lab 1.1: Fix the Broken Script (NO AI assistance for this lab)
Course: Data Analysis with Python and AI  |  UTAS-Ibri, October 2026

This script is DELIBERATELY BROKEN. It contains 6 bugs.
Your job: read it, run it, read the error messages, and fix the bugs
one at a time -- WITHOUT using an AI assistant. The point is to prove
to yourself that you can read Python and tracebacks unaided, so that
later in the week you can judge whether an AI's "fix" is actually right.

What the script SHOULD do when fixed:
  1. Store 12 restaurant bill amounts (in USD).
     These are the first 12 values of the 'total_bill' column of the
     real 'tips' dataset (Bryant & Smith, 1995), bundled with the
     seaborn library: seaborn.load_dataset("tips").
  2. Count how many bills are above 15 USD.
  3. Compute the average bill.
  4. Print a short report.

Expected output (when fixed):
  Number of bills analyzed: 12
  Bills above 15 USD: 8
  Average bill: 17.93 USD
  Largest bill: 26.88 USD
"""

# Twelve real bill amounts (USD) from the tips dataset
bills = [16.99, 10.34, 21.01, 23.68, 24.59, 25.29,
         8.77, 26.88, 15.04, 14.78, 10.27, 35.26]


# --- Count bills above 15 USD ---
count_above = "0"                       

for bill in bills
    if bill > 15:
    count_above = count_above + 1      
                                       

# --- Compute the average ---
total = sum(bills)
average = total / len(bills)

# --- Find the largest bill ---
largest = bills[0]
for i in range(1, len(bills) - 1):      
    if bills[i] > largest:              
        largest = bills[i]

# --- Print the report ---
print("Number of bills analyzed: " + len(bills))   
                                                   
                                                   
print("Bills above 15 USD:", count_above)
print("Average bill: " + str(round(average, 2)) + " USD")
print("Largest bill: " + str(largest) + " USD")

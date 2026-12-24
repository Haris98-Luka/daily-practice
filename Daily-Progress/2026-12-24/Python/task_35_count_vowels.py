# Daily Practice Task 35
# Date: 2026-12-24
# Category: Python
#
# Task: Write a program to count vowels in a string.
# Approach: Check every character against the set of vowels.

text = "Daily practice makes perfect"
vowels = "aeiouAEIOU"
count = sum(1 for ch in text if ch in vowels)
print("Vowels:", count)

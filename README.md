# alu-interview

# Minimum Operations

This project solves the minimum operations problem where we need to calculate the fewest number of operations (Copy All and Paste) to achieve exactly n 'H' characters in a file.

## Problem
Starting with a single 'H' in a text file, we can only perform two operations:
1. Copy All: Copy all characters in the file
2. Paste: Paste the copied characters

## Solution Approach
The solution uses prime factorization. The minimum number of operations equals the sum of the prime factors of n.

## Example
- n = 9 (3 × 3): 3 + 3 = 6 operations
- n = 12 (2 × 2 × 3): 2 + 2 + 3 = 7 operations

## Files
- 0-minoperations.py: Contains the minOperations function
- 0-main.py: Test cases

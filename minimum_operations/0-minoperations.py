#!/usr/bin/python3
"""
Minimum Operations module
"""


def minOperations(n):
    """
    Calculate the fewest number of operations needed
    to result in exactly n H characters in a file.

    Args:
        n (int): Target number of H characters

    Returns:
        int: Minimum operations needed, 0 if impossible
    """
    if n <= 1:
        return 0

    ops = 0
    divisor = 2

    while n > 1:
        while n % divisor == 0:
            ops += divisor
            n //= divisor
        divisor += 1

    return ops

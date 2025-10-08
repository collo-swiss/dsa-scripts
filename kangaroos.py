#!/bin/python3

import math
import os
import random
import re
import sys

def kangaroo(x1, v1, x2, v2):
    # Write your code here
    if x2 > x1 and v2 > v1:
        return "NO"
    try:
        if (x1 - x2) % (v2 - v1) == 0 and v1>v2:
            return "YES"
        else:
            return "NO"
    except Exception as e:
        return "NO"

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    x1 = 43

    v1 = 2

    x2 = 70

    v2 = 2

    result = kangaroo(x1, v1, x2, v2)

    print(result)

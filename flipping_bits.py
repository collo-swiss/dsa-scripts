#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'flippingBits' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts LONG_INTEGER n as parameter.
#

def flippingBits(n):
    # Write your code here
    binary = "{:032b}".format(n)
    print(binary)
    result = ''.join(['1' if i == '0' else '0'
                     for i in binary])
    
    number = int(result, 2)
    return number

if __name__ == '__main__':
    q = 1

    for q_itr in range(q):
        # n = int(input().strip())
        n = 1

        result = flippingBits(n)

        print(result)


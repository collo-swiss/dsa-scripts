#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'bitwiseAnd' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER N
#  2. INTEGER K
#

def bitwiseAnd(N, K):
    # Write your code here
    min = 0
    for i in range(1, N+1):
        for j in range(i+1, N+1):
            b_and = i & j
            print("i: {}, j: {} = &: {}".format(i, j, b_and))
            
            if b_and < K and b_and > min:
                min = b_and
    return min
    
if __name__ == '__main__':
    # t = int(input().strip())
    t = [
        '5 2',
        '8 5',
        '2 2'
    ]

    for each in t:
        first_multiple_input = each.rstrip().split()

        count = int(first_multiple_input[0])

        lim = int(first_multiple_input[1])

        res = bitwiseAnd(count, lim)

        print(res)

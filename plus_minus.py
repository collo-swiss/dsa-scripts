import math
import os
import random
import re
import sys

#
# Complete the 'plusMinus' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def plusMinus(arr):
    # Write your code here
    pos = 0
    neg = 0
    zer = 0
    length = len(arr)
    
    for num in arr:
        if num > 0:
            print("Adding positive: {} and current pos: {}".format(num, pos))
            pos = pos + 1
        elif num < 0:
            print("Adding negative: {} and current neg: {}".format(num, neg))
            neg = neg + 1
        else:
            print("Adding zero: {} and current zero: {}".format(num, zer))
            zer = zer + 1
            
    print(round(pos/length, 6))
    print(round(neg/length, 6))
    print(round(zer/length, 6))

if __name__ == '__main__':
    # n = int(input().strip())
    n = 6

    # arr = list(map(int, input().rstrip().split()))
    arr = [-4, 3, -9, 0, 4, 1]

    plusMinus(arr)
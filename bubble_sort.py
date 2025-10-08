#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())

    a = list(map(int, input().rstrip().split()))

    # Write your code here
    length = len(a)
    total_swaps = 0
    for index in range(length):
        num_swaps = 0
        
        for j in range(length - 1):
            if a[j] > a[j + 1]:
                temp = a[j]
                a[j] = a[j+1]
                a[j + 1] = temp
                num_swaps += 1
        total_swaps += num_swaps
        if num_swaps == 0:
            break
            
print("Array is sorted in {} swaps.".format(total_swaps))
print("First Element: {}".format(a[0]))
print("Last Element: {}".format(a[-1]))
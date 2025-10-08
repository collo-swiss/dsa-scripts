#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'findMedian' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def findMedian(arr):
    # Write your code here
    res_list = sorted(arr)
    length = len(res_list)
    middle = length // 2
    
    median = res_list[middle+1]
    return median

if __name__ == '__main__':

    # n = int(input().strip())

    # arr = list(map(int, input().rstrip().split()))
    arr = [0,1,2,4,6,5,3]

    result = findMedian(arr)

    fptr.write(str(result) + '\n')

    fptr.close()

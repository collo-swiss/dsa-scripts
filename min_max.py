import math
import os
import random
import re
import sys

#
# Complete the 'miniMaxSum' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def miniMaxSum(arr):
    # Write your code here
    a = arr[1] + arr[2] + arr[3] + arr[4]
    b = arr[0] + arr[2] + arr[3] + arr[4]
    c = arr[0] + arr[1] + arr[3] + arr[4]
    d = arr[0] + arr[1] + arr[2] + arr[4]
    e = arr[0] + arr[1] + arr[2] + arr[3]
    
    b_arr = [a, b, c, d, e]
    print("Array of sums: {}".format(b_arr))

    c_arr = sorted(b_arr)
    print("Sorted array: {}".format(c_arr))
    min = c_arr[0]
    max = c_arr[4]
    print("{} {}".format(min, max))

if __name__ == '__main__':

    # arr = list(map(int, input().rstrip().split()))
    arr = [1, 2, 3, 4, 5]

    miniMaxSum(arr)
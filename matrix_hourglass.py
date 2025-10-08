import math
import os
import random
import re
import sys



if __name__ == '__main__':

    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))
        
    length = 6
    row_len = length - 2
    col_len = length - 2
    max_sum = -100000

    for i in range(0, row_len):
        for j in range(0, col_len):
            sum = arr[i][j] + arr[i][j + 1] + arr[i][j + 2] + arr[i+1][j+1] + arr[i+2][j] + arr[i+2][j+1] + arr[i+2][j+2]
            # print("sum is: {}".format(sum))
            if sum > max_sum:
                max_sum = sum
            
    print(max_sum)
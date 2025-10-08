#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'countSubstrings' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING input_str as parameter.
#
def digit_map(char):
    if char in ['a', 'b']:
        return 1
    elif char in ['c', 'd', 'e']:
        return 2
    elif char in ['f', 'g', 'h']:
        return 3
    elif char in ['i', 'j', 'k']:
        return 4
    elif char in ['l', 'm', 'n']:
        return 5
    elif char in ['o', 'p', 'q']:
        return 6
    elif char in ['r', 's', 't']:
        return 7
    elif char in ['u', 'v', 'w']:
        return 8
    elif char in ['x', 'y', 'z']:
        return 9
            
def countSubstrings(input_str):
    # Write your code here
    string_length = len(input_str)
    special = 0
    # for each in input_str:
    #     total = digit_map(each)
    #     length = 1
    #     if (total % length) == 0:
    #         special += 1
    # return special
    for a in range(1,string_length + 1):
        for i in range(string_length - a + 1):

            j = i + a - 1
 
            for each in range(i,j + 1):
                # print(input_str[each],end="")
                sub_string = input_str[each]
                # print(sub_string)
                total = 0
                sub_length = len(sub_string)
                # print(sub_length)
                for char in sub_string:
                    print(char)
                    value = digit_map(char)
                    print(value)
                    total = total + value
                # print(total)
                
                if (total % sub_length) == 0:
                    special += 1
    return special

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    input_str = input()

    result = countSubstrings(input_str)

    fptr.write(str(result) + '\n')

    fptr.close()

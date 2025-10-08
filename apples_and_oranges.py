#!/bin/python3

import math
import os
import random
import re
import sys

def countApplesAndOranges(s, t, a, b, apples, oranges):
    landed_apples = 0
    landed_oranges = 0
    house = range(s, t)
    
    for apple in apples:
        if a + apple >= s and a + apple <= t:
            landed_apples += 1
    
    for orange in oranges:
        if b + orange >= s and b + orange <= t:
            landed_oranges += 1
            
    print(landed_apples)
    print(landed_oranges)

if __name__ == '__main__':
    # first_multiple_input = input().rstrip().split()
    s = 2
    t = 3

    # second_multiple_input = input().rstrip().split()
    a = 1
    b = 5

    m = 1
    n = 1

    apples = [2]
    oranges = [-2]

    countApplesAndOranges(s, t, a, b, apples, oranges)
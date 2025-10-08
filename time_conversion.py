#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeConversion' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def timeConversion(s):
    # Write your code here
    hour, minute, last = s.split(":")
    time = last[2:]
    second = last[:2]
    
    if time == 'AM':
        if hour == '12':
            hour = '00'
        return "{}:{}:{}".format(hour, minute, second)
    else:
        if hour == '12':
            return "{}:{}:{}".format(hour, minute, second)
        print(hour)
        hour = int(hour) + 12
        print(hour)
        if hour == 24:
            hour = '00'
        return "{}:{}:{}".format(hour, minute, second)

if __name__ == '__main__':
    # fptr = open(os.environ['OUTPUT_PATH'], 'w')

    # s = input()
    s = "12:45:54PM"

    result = timeConversion(s)

    print(result)

#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    # N = int(input().strip())
    N = [
        'alice alice@alicegmail.com',
        'riya riya@gmail.com',
        'julia julia@julia.me',
        'julia sjulia@gmail.com',
        'julia julia@gmail.com',
        'samantha samantha@gmail.com',
        'tanya tanya@gmail.com',
        'riya ariya@gmail.com',
        'julia bjulia@julia.me',
        'julia csjulia@gmail.com',
        'julia djulia@gmail.com',
        'samantha esamantha@gmail.com',
        'tanya ftanya@gmail.com',
        'riya riya@live.com',
        'julia julia@live.com',
        'julia sjulia@live.com',
        'julia julia@live.com',
        'samantha samantha@live.com',
        'tanya tanya@live.com',
        'riya ariya@live.com',
        'julia bjulia@live.com',
        'julia csjulia@live.com',
        'julia djulia@live.com',
        'samantha esamantha@live.com',
        'tanya ftanya@live.com',
        'riya gmail@riya.com',
        'priya priya@gmail.com',
        'preeti preeti@gmail.com',
        'alice alice@gmail.com',
        'alice gmail.alice@gmail.com'
    ]

    names = []
    for each in N:
        first_multiple_input = each.rstrip().split()

        firstName = first_multiple_input[0]

        emailID = first_multiple_input[1]
        
        if re.search(r"\bgmail.com\b", emailID):
            names.append(firstName)
    
    names = sorted(names)
    for name in names:
        print(name)
    print(len(names))

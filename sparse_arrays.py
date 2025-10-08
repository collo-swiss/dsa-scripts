#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'matchingStrings' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. STRING_ARRAY strings
#  2. STRING_ARRAY queries
#

def matchingStrings(strings, queries):
    # Write your code here
    # queries_count = len(queries)
    # final = [0] * queries_count
    
    # for index, query in enumerate(queries):
    #     count = 0
    #     for each in stringList:
    #         if query == each:
    #             count += 1
    #     final[index] = count
    # return final
    results=[]
    for i in queries:
        results.append(strings.count(i)) 
    return results

    # return resp

if __name__ == '__main__':

    # strings_count = int(input().strip())

    # strings = []

    # for _ in range(strings_count):
    #     strings_item = input()
    #     strings.append(strings_item)
    strings = ['aba','baba','aba','xzxb']

    # queries_count = int(input().strip())

    # queries = []

    # for _ in range(queries_count):
    #     queries_item = input()
    #     queries.append(queries_item)
    queries = ['aba','xzxb','ab']

    res = matchingStrings(strings, queries)

    # fptr.write('\n'.join(map(str, res)))
    # fptr.write('\n')

    # fptr.close()
    print(res)

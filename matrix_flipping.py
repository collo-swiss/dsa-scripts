#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'flippingMatrix' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY matrix as parameter.
#

def flippingMatrix(matrix):
    # Write your code here
    length = len(matrix)-1
    num_groups = (len(matrix)**2)/4
    iterator = int(num_groups**(1/2))
    groups = []

    for i in range(iterator):
        for j in range(iterator):
            groups.append([matrix[i][j], matrix[i][length-j], matrix[length-i][j], matrix[length-i][length-j]])
    maxs = []
    for i in range(len(groups)):
        maxs.append(max(groups[i]))

    return sum(maxs)


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        n = int(input().strip())

        matrix = []

        for _ in range(2 * n):
            matrix.append(list(map(int, input().rstrip().split())))

        result = flippingMatrix(matrix)

        fptr.write(str(result) + '\n')

    fptr.close()

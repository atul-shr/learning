#!/bin/python3

import math
import os
import random
import re
import sys




first_multiple_input = input().rstrip().split()

n = int(first_multiple_input[0])

m = int(first_multiple_input[1])

# print(n)
# print(m)

matrix = []

for _ in range(n):
    matrix_item = input()
    matrix.append(matrix_item)


print(matrix)

final_str = ""

for cols in range(0, 3):
    for items in matrix:
        final_str += items[cols]

print(final_str)


pattern = re.compile('\W')
string = re.sub(pattern, '', final_str)
print(string)

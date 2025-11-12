import math
import os
import random
import re
import sys

if __name__ == '__main__':
    n = int(input().strip())
    print(n % 2)
    if n % 2 != 0:
        print("in 1")
        print("Weird")
    elif 1 < n < 6:
        print("in 2")
        print("Not Weird")
    elif 6 <= n < 20:
        print("in 3")
        print("Weird")
    elif n > 20:
        print("in 4")
        print("Not Weird")

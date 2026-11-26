'''
This is not just code; it's war. Against Myself!
'''

import sys
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from itertools import accumulate
from math import gcd, isqrt

input = sys.stdin.buffer.readline


def I():
    return input().decode().rstrip("\r\n")


def II():
    return int(input())


def MI():
    return map(int, input().split())


def LI():
    return input().decode().split()


def LII():
    return list(map(int, input().split()))


def GMI():
    return (int(x) - 1 for x in input().split())


def LGMI():
    return [int(x) - 1 for x in input().split()]


def OUT(values):
    sys.stdout.write(" ".join(map(str, values)) + "\n")


def solve():
    n = II()
    s = I()
    o,z = 0,0
    ones = []
    zeros = []
    for i in range(n):
        if s[i] == '1':
            o +=1
            ones.append(i + 1)
        else:
            z += 1
            zeros.append(i + 1)

    if o % 2 == 0:
        if o == 0:
            print(0)
        else:
            print(o)
            print(*ones)
    elif o % 2 and z % 2:
        print(z)
        print(*zeros)
    else:
        print(-1)




def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
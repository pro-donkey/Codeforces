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
    a = LII()
    b = LII()
    cnt = 0
    arr = []
    mn = 0

    for i in range(n):
        d = b[i] - a[i]

        if d > 0:
            cnt += 1
            mn = d
        else:
            arr.append(-d)

        if cnt > 1:
            break

    if cnt > 1:
        print("NO")
    elif cnt == 0:
        print("YES")
    else:
        if min(arr) < mn:
            print("NO")
        else:
            print("YES")


def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
'''
This is not just code; it's war. Against Myself!
'''

import sys
import math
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
    n,k,q = MI()
    arr = LII()
    ans = []
    cnt = 0
    for i in range(n):
        if arr[i] <= q:
            cnt += 1
        else:
            ans.append(cnt)
            cnt = 0
    if cnt != 0:
        ans.append(cnt)
    days = 0
    for val in ans:
        if val >= k:
            m = val - k + 1
            days += (m*(m+1))//2
    print(days)

def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
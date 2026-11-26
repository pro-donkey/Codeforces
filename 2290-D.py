'''
This is not just code; it's war. Against Myself!

Watched the Solution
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
    arr = []

    for i in range(n // 2):
        j = n - i - 1
        x, y = ord(s[i]), ord(s[j])

        if x > y:
            x, y = y, x

        arr.append([x, y])

    if not arr:
        print(0)
        return

    arr.sort()
    L, R = arr[0]
    ans = 0

    for i in range(1, len(arr)):
        if arr[i][0] <= R:
            R = max(R, arr[i][1])
        else:
            ans += R - L
            L, R = arr[i]

    ans += R - L
    print(ans)
        


def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
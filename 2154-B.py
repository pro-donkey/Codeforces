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
    arr = LII()

    mx_arr = [0] * n
    mx = arr[0]

    for i in range(n):
        mx = max(mx, arr[i])
        mx_arr[i] = mx

    ans = 0

    for i in range(0, n, 2):
        left = mx_arr[i - 1] if i > 0 else float('inf')
        right = mx_arr[i + 1] if i + 1 < n else float('inf')

        limit = min(left, right)

        ans += max(0, arr[i] - limit + 1)

    print(ans)
def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
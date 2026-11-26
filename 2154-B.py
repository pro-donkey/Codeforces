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
    mx_arr  = [arr[0]]*n 
    mx = arr[0]
    for i in range(1,n):
        mx = max(mx,arr[i])
        mx_arr[i] = mx
    k = n 
    if n % 2 == 0:
        k = n - 1
    cnt = 0
    for j in range(1,k,2):
        if arr[j] <= arr[j - 1] and arr[j] <= arr[j + 1]:
            cnt += abs(2 * mx_arr[j] - arr[j-1] - arr[j + 1] - 2 )
        elif arr[j] <= arr[j - 1] :
            cnt += abs(mx_arr[j] - arr[j - 1] - 1)
        elif arr[j] <= arr[j + 1]:
            cnt += abs(mx_arr[j] - arr[j + 1] - 1)

    print(cnt) 

def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
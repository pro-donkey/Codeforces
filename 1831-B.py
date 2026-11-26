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
    mp = {}
    cnt = 1
    for i in range(1,n):
        if a[i] == a[i - 1]:
            cnt += 1
        else:
            if a[i-1] in mp:
                mp[a[i-1]] = max(mp[a[i-1]],cnt) 
            else:
                mp[a[i-1]] = cnt 
            cnt = 1
    if a[-1] in mp:
        mp[a[-1]] = max(mp[a[-1]],cnt) 
    else:
        mp[a[-1]] = cnt 
    cnt = 1
    mp2 = {}
    for j in range(1,n):
        if b[j] == b[j - 1]:
            cnt += 1
        else:
            if b[j-1] in mp2:
                mp2[b[j-1]] = max(mp2[b[j-1]],cnt) 
            else:
                mp2[b[j-1]] = cnt 
            cnt = 1
    if b[-1] in mp2:
        mp2[b[-1]] = max(mp2[b[-1]],cnt) 
    else:
        mp2[b[-1]] = cnt 

    mmx1 = max([val for val in mp.values()])
    mmx2 = max([val for val in mp2.values()])
    mmx = max(mmx1,mmx2)
    for key in mp:
        if key in mp2:
            mmx = max(mmx,mp[key] + mp2[key])
    print(mmx)


def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
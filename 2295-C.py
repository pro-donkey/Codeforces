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

def func(arr,x):
    n = len(arr)
    ans = ['-']*n
    for i in range(1,n):
        if arr[i-1] > arr[i]:
            if arr[i] + x >= arr[i-1]:
                ans[i] = '+'
                arr[i] += x
            else:
                arr[i] *= x
                ans[i] = '*'

    return ans
def check_once(arr,x):
        n = len(arr)
        for i in range(1,n):
            if arr[i-1] > arr[i]:
                return False

        return True


def solve():
    n, x = MI()
    arr = LII()
    cnt = 0
    for i in range(1,n):
        if arr[i-1] - arr[i] > 0:
            cnt += 1
        else:
            continue 

    if cnt > 2:
        print(-1)
    else:
        ans = func(arr,x)
        check = check_once(arr,x)
        if check:
            print(''.join(ans)) 
        else:
            print(-1)
    
            


def main():
    t = II()
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
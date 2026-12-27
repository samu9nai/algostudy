import math
import sys

input = sys.stdin.readline

a, b, c = map(int, input().split())
res = (a + 1) * (b + 1) / (c + 1) - 1

print(math.floor(res))

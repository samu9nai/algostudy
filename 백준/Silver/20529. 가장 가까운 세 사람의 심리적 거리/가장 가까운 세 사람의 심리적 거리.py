import sys
from itertools import combinations
input = sys.stdin.readline

def dist(a, b):
    return sum(x != y for x, y in zip(a, b))

for _ in range(int(input())):
    n = int(input())
    m = input().split()

    if n > 32:
        print(0)
        continue

    print(min(dist(a, b) + dist(b, c) + dist(a, c)
              for a, b, c in combinations(m, 3)))
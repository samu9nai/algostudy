import sys

input = sys.stdin.readline

t, s = map(int, input().split())

if s == 1 :
    print(280)
else :
    if 0 <= t <= 11 :
        print(280)
    elif 12 <= t <= 16 :
        print(320)
    else :
        print(280)
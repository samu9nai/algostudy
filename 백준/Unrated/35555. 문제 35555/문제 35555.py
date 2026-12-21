import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])

    roh = [False] * (n + 1)
    cheon = [False] * (n + 1)
    cnt = 0
    best = 0
    idx = 2
        
    for _ in range(q):
        t = int(data[idx])
        x = int(data[idx + 1])
        idx += 2

        if t == 1:
            if not roh[x]:
                roh[x] = True
                if cheon[x]:
                    cnt += 1
        elif t == 2:
            if not cheon[x]:
                cheon[x] = True
                if roh[x]:
                    cnt += 1
        else:
            if roh[x] and cheon[x]:
                cnt -= 1
            roh[x] = False
            cheon[x] = False

        if cnt > best:
            best = cnt

    print(best)

main()
import sys
from collections import deque

# sys.setrecursionlimit(10**6)  # C問題以降など再帰を使う場合


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n = int(input())
    a=[]
    for i in range(n):
        alist = list(map(int, input().split()))
        a.append(alist)
    b=[]
    for i in range(n):
        b.append([float("INF")]*n)
    wk=deque()
    wk.append([0,0,0])
    direction=[[-1,0],[1,0],[0,-1],[0,1]]
    ans=float("INF")
    while len(wk)>0:
        x,y,cost=wk.popleft()
        b[x][y]=cost
        if x==n-1 and y==n-1:
            ans=min(ans,cost)
            break
        for dx,dy in direction:
            x2=x+dx
            y2=y+dy
            if 0<=x2<n and 0<=y2<n:
                if (x+y)%2==1:
                    if a[x][y]<a[x2][y2]:
                        if b[x2][y2]>cost+1:
                            b[x2][y2]=cost+1
                            wk.append([x2,y2,cost+1])
                else:
                    if a[x][y]>a[x2][y2]:
                        if b[x2][y2]>cost+1:
                            b[x2][y2]=cost+1
                            wk.append([x2,y2,cost+1])
    if ans==float("INF"):
        print(-1)
    else:
        print(ans+1)
    pass


if __name__ == "__main__":
    main()

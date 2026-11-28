import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n,m = map(int, input().split())
    alist = list(map(int, input().split()))
    xy=[]
    for i in range(m):
        x,y = map(int, input().split())
        xy.append([x,y])
    
    for i in range(m):
        x,y=xy[i]
        alist.remove(x)
        alist.append(y)
    alist.sort()
    ans=[]
    for i in range(n):
        ans.append(str(alist[i]))
    print(" ".join(ans))
    pass


if __name__ == "__main__":
    main()

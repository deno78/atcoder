import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    a, b = map(int, input().split())
    if b>=2*a:
        print(-1)
        exit()
    ans=1
    wk=a
    while wk<b:
        ans+=1
        a=a/2
        wk+=a
    print(ans)
    pass


if __name__ == "__main__":
    main()

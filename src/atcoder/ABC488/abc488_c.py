import sys

# sys.setrecursionlimit(10**6)  # C問題以降など再帰を使う場合


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n = int(input())
    s = input()
    blist=[]
    wk=0
    blist.append(0)
    for i in range(n):
        if s[i]=="0":
            wk+=1
        blist.append(wk)
    cnt=n-blist[-1]
    ans=float("INF")
    for i in range(n-cnt+1):
        wk=blist[i+cnt]-blist[i]
#        print(i,i+cnt,s[i:i+cnt],s,wk)
        ans=min(ans,wk)
    print(ans)
    pass


if __name__ == "__main__":
    main()

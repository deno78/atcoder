import sys

# sys.setrecursionlimit(10**6)  # C問題以降など再帰を使う場合


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n = int(input())
    clist = list(map(int, input().split()))
    cdict={}
    p1=0
    cnt=0
    for i in range(1,n):
        c1=clist[p1]
        c2=clist[i]
        if c1==c2:
            cnt+=1
        else:
            cdict[p1]=cnt+1
            p1=i
            cnt=0
    cdict[p1]=cnt+1
    ans=[]
    for k,v in cdict.items():
        if k==0:
            for x in range(v):
                ans.append(v-x)
        elif k+v==n:
            for x in range(v):
                ans.append(x+1)
        else:
            for x in range(v):
                if x<v//2:
                    ans.append(x+1)
                else:
                    ans.append(v-x)

    ans2=[]
    for a in ans:
        ans2.append(str(a))
    print(" ".join(ans2))


if __name__ == "__main__":
    main()

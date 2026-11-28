import sys

# sys.setrecursionlimit(10**6)  # C問題以降など再帰を使う場合


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n,k = map(int, input().split())
    s = input()
    ans=0
    for i in range(k):
        l=n//k
        cnt=0
        c0=s[i]
        if c0=="o":
            cnt+=1
        for j in range(1,l+1):
            if i+j*k<n:
                c1=s[i+j*k]
#                print(i,c0,c1,cnt)
                if c0=="." and c1=="o":
                    cnt+=1
                c0=c1
#        print(i,cnt)
        ans+=cnt
    print(ans)
    pass


if __name__ == "__main__":
    main()

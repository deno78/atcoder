import sys
from bisect import bisect_left,bisect_right
# sys.setrecursionlimit(10**6)  # C問題以降など再帰を使う場合


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n = int(input())
    s = input()
    alist=[]
    blist=[]
    clist=[]
    cnt_a=0
    cnt_b=0
    cnt_c=0
    for i in range(n):
        c=s[i]
        if c=="A":
            cnt_a+=1
        elif c=="B":
            cnt_b+=1
        elif c=="C":
            cnt_c+=1
        alist.append(cnt_a)
        blist.append(cnt_b)
        clist.append(cnt_c)

    min_a=bisect_left(alist,1)
    min_b=bisect_left(blist,1)
    min_c=bisect_left(clist,1)
    min_l=max(min_a,min_b,min_c)
    ans = 0
    for r in range(min_l, n - 1):
        if cnt_a - alist[r] < 1 or cnt_b - blist[r] < 1 or cnt_c - clist[r] < 1:
            break
        max_a = bisect_right(alist, alist[r] - 1) - 1
        max_b = bisect_right(blist, blist[r] - 1) - 1
        max_c = bisect_right(clist, clist[r] - 1) - 1
        max_l = min(max_a, max_b, max_c)
        ans += max(0, max_l - min_l + 1)
    print(ans)
    pass


if __name__ == "__main__":
    main()

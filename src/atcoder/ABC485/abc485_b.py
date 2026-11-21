import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n,m = map(int, input().split())
    slist=[]
    for i in range(n):
        s = input()
        slist.append(s)
    for i in range(n):
        wk=0
        for c in slist[i]:
            if c=="x":
                wk+=1
        if wk==m:
            print("Faucet",i+1)
            return
    for i in range(m):
        wk=0
        for j in range(n):
            if slist[j][i]=="x":
                wk+=1
        if wk==n:
            print("Drain",i+1)
            return
    

if __name__ == "__main__":
    main()

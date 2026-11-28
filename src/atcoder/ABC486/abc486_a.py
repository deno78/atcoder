import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n = int(input())
    s = input()
    ans=[]
    for t in s:
        if t=="A":
            ans.append("Alpha")
        elif t=="B":
            ans.append("Bravo")
        elif t=="C":
            ans.append("Charlie")
    print(" ".join(ans))
    pass


if __name__ == "__main__":
    main()

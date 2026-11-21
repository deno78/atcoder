import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    a, b = map(int, input().split())
    if a*b>0:
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()

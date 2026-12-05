import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    a, b = map(int, input().split())
    if a*2.54>b:
        print("A")
    else:
        print("B")
    pass


if __name__ == "__main__":
    main()

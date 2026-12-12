import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    s = input()
    t=set([])
    for c in s:
        t.add(c)
    print("".join(list(t)))
    pass


if __name__ == "__main__":
    main()

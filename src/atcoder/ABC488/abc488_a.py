import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    s = input()
    t = input()
    u = input()
    for i in range(2):
        for j in range(2):
            if s[i]+t[j]==u:
                print("Yes")
                return
    print("No")


if __name__ == "__main__":
    main()

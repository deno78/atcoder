import sys

# sys.setrecursionlimit(10**6)  # C問題以降など再帰を使う場合


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n, m = map(int, input().split())
    if m < n or m > 2 * n:
        print(-1)
        return

    s_pts = [tuple(map(int, input().split())) for _ in range(n)]
    t_pts = [tuple(map(int, input().split())) for _ in range(m)]

    s_min = min(s_pts)
    s_max = max(s_pts)
    t_min = min(t_pts)
    t_max = max(t_pts)

    k1_r = t_min[0] - s_min[0]
    k1_c = t_min[1] - s_min[1]
    k2_r = t_max[0] - s_max[0]
    k2_c = t_max[1] - s_max[1]

    offset = 1 << 20
    t_set = {((r + offset) << 22) | (c + offset) for r, c in t_pts}
    covered = set()

    for r, c in s_pts:
        p1 = ((r + k1_r + offset) << 22) | (c + k1_c + offset)
        if p1 not in t_set:
            print(-1)
            return
        p2 = ((r + k2_r + offset) << 22) | (c + k2_c + offset)
        if p2 not in t_set:
            print(-1)
            return
        covered.add(p1)
        covered.add(p2)

    if len(covered) != m:
        print(-1)
        return

    if k1_r == k2_r and k1_c == k2_c:
        print(1)
        print(k1_r, k1_c)
    else:
        print(2)
        print(k1_r, k1_c)
        print(k2_r, k2_c)


if __name__ == "__main__":
    main()

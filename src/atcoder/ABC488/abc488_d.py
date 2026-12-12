from collections import deque
import sys


def input():
    return sys.stdin.readline().rstrip("\r\n")


def main():
    n = int(input())
    # 0-indexed に変換 (部屋 0 〜 n-1)
    p = [x - 1 for x in map(int, input().split())]

    # 入次数と逆辺グラフを構築
    indeg = [0] * n
    rev = [[] for _ in range(n)]
    for i, nxt in enumerate(p):
        indeg[nxt] += 1
        rev[nxt].append(i)

    # 1. 入次数が 0 の頂点から順に削り、サイクル（ループ）上の頂点だけを残す
    is_cycle = [True] * n
    q = deque(i for i in range(n) if indeg[i] == 0)
    while q:
        u = q.popleft()
        is_cycle[u] = False
        nxt = p[u]
        indeg[nxt] -= 1
        if indeg[nxt] == 0:
            q.append(nxt)

    # 2. 各サイクル（連結成分）ごとに「位相」を割り振って集計する
    visited = [False] * n
    ans = 0

    for i in range(n):
        if not is_cycle[i] or visited[i]:
            continue

        # サイクルを1周たどってリストにまとめる
        cycle = []
        curr = i
        while not visited[curr]:
            visited[curr] = True
            cycle.append(curr)
            curr = p[curr]

        cycle_len = len(cycle)
        # 位相 (0 〜 cycle_len - 1) ごとの人数を数える
        phase_count = [0] * cycle_len
        bfs_q = deque()

        for idx, u in enumerate(cycle):
            phase_count[idx] += 1
            bfs_q.append((u, idx))

        # サイクルの各頂点から逆向きに木をたどり、位相を -1 (mod cycle_len) していく
        while bfs_q:
            u, ph = bfs_q.popleft()
            nph = (ph - 1) % cycle_len
            for v in rev[u]:
                if not is_cycle[v]:
                    phase_count[nph] += 1
                    bfs_q.append((v, nph))

        # 同じ位相を持つグループ内から2人選ぶ組合せを足す
        for c in phase_count:
            ans += c * (c - 1) // 2

    print(ans)


if __name__ == "__main__":
    main()

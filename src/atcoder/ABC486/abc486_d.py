n=int(input())
lp=[]
for i in range(n):
    l,p=map(int,input().split())
    lp.append([l,p])    

INF = 10**18
dp = [INF] * (n + 1)
dp[1] = 0

# N-1 番目（0-indexed で n-2）まで戦うか選ぶ
for i in range(n - 1):
    l, p = lp[i]
    max_lv = i + 1
    if l > max_lv:
        continue
    # 同じモンスターを複数回倒さないよう降順に更新
    for j in range(max_lv, l - 1, -1):
        if dp[j] + p < dp[j + 1]:
            dp[j + 1] = dp[j] + p

ln, pn = lp[-1]
if ln > n:
    print(-1)  # ※「倒せない場合」の出力指定に合わせて変更してください
else:
    best = min(dp[ln:])
    if best >= INF:
        print(-1)
    else:
        print(best + pn)
    

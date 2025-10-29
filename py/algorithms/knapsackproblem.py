weight = [1, 2, 3, 4, 5]; value = [5, 4, 3, 2, 1]
W = 15; n = 5

dp = [0]*(W + 1)
for i in range(n):
    for j in range(W, weight[i]-1, -1):
        dp[j] = max(dp[j], value[i]+ dp[j - weight[i]]);
        print(dp)
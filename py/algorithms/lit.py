from typing import List

def lit(arr: List[int]):
    n = len(arr)
    dp = [1]*n
    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j]+1)
                print(dp)

lit([8, 3, 4, 6, 5, 2, 0, 7, 9, 1])
class Solution:
    def flowerGame(self, n: int, m: int) -> int:
        oddn = evenn = oddm = evenm = 0
        if n%2==0: oddn = n//2; evenn = n//2
        else: oddn = n//2 + 1; evenn = n//2

        if m%2==0: oddm = m//2; evenm = m//2
        else: oddm = m//2 + 1; evenm = m//2

        return (oddn*evenm)+(oddm*evenn)
print(Solution.flowerGame(Solution, 1, 5))
class Solution(object):
    def solveQueries(self, nums, queries):
        dists = []

        for query in queries:
            ukl, ukr = query-1, query+1; cnt = 1
            
            while True:
                if ukl == -1:
                    ukl += len(nums)

                if ukr == len(nums):
                    ukr -= len(nums)

                if ukl == ukr == query:
                    dists.append(-1)
                    break
                
                if nums[ukl] == nums[query] or nums[ukr] == nums[query]:
                    dists.append(cnt)
                    break
                
                ukl -= 1; ukr += 1; cnt += 1

        return dists
    
sol = Solution
print(sol.solveQueries(sol, [1,3,1,4,1,3,2], [0,3,5]))

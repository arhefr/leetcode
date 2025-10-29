from typing import List

class Solution:
    def deleteDuplicateFolder(self, paths: List[List[str]]) -> List[List[str]]:
        print(sorted(paths, key=lambda x: len(x), reverse=1))
s = Solution; paths = [["a"],["c"],["d"],["a","b"],["c","b"],["d","a"]]
print(s.deleteDuplicateFolder(s, paths))
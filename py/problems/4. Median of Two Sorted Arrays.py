from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:   
        n = len(nums1)+len(nums2) 
        if len(nums1) == 0:
            merged = nums2
        elif len(nums2) == 0:
            merged = nums1
        else:
            wantlen = n//2 + 1
            if nums2[0] < nums1[0]:
                return self.findMedianSortedArrays(nums2, nums1)
            
            len1 = len(nums1); len2 = len(nums2)
            i = 0; j = 0; merged = []
            while i < len1 and j < len2 and i+j!=wantlen:
                if nums1[i] <= nums2[j]:
                    merged.append(nums1[i]); i += 1
                else:
                    merged.append(nums2[j]); j += 1

            if i+j!=wantlen:
                if i < len1:
                    for k in range(i, len1):
                        merged.append(nums1[k])
                elif j < len2:
                    for k in range(j, len2):
                        merged.append(nums2[k])
        
        if n%2 != 0:
            return merged[n//2]
        else:
            return (merged[n//2] + merged[(n//2)-1])/2
            
        
s = Solution; nums1 = [1, 3]; nums2 = [2]
print(s.findMedianSortedArrays(s, nums1, nums2))
from typing import List
arr = [1, 2, 3, 4, 7, 6, 7, 8, 9]; n = len(arr); t = [0]*4*n

def build(arr: List[int], v: int, tl: int, tr: int):
    if (tl == tr):
        t[v] = arr[tl]
    else:
        tm = (tl+tr)//2
        build(arr, v*2, tl, tm)
        build(arr, v*2+1, tm+1, tr)
        t[v] = t[v*2] + t[v*2+1]

def sum(v: int, tl: int, tr: int, l: int, r: int):
    if l > r:
        return 0
    
    if l == tl and r == tr:
        return t[v]
    tm = (tl+tr)//2
    return sum(v*2, tl, tm, l, min(r, tm)) + sum(v*2+1, tm+1, tr, max(l,tm+1), r)

def update(v: int, tl: int, tr: int, pos: int, val: int):
    if tl == tr:
        t[v] = val
    else:
        tm = (tl+tr)//2
        if pos <= tm:
            update(v*2, tl, tm, pos, val)
        else:
            update(v*2+1, tm+1, tr, pos, val)
        t[v] = t[v*2] + t[v*2+1]


class Solution(object):
    def numOfUnplacedFruits(self, fruits, baskets):
        n = len(fruits)
        seg = [0] * (4 * n + 1)

        def Update(p):
            seg[p] = max(seg[p*2], seg[p*2+1])

        def Build(p, l, r):
            if l == r:
                seg[p] = baskets[l]
                return
            mid = (l + r) // 2
            Build(p*2, l, mid)
            Build(p*2+1, mid + 1, r)
            Update(p)

        def Assign(x, v, p, l, r):
            if x < l or x > r:
                return
            if l == r:
                seg[p] = v
                return
            mid = (l + r) // 2
            Assign(x, v, p * 2, l, mid)
            Assign(x, v, p * 2 + 1, mid + 1, r)
            Update(p)

        def FirstLarger(v, p, l, r):
            if seg[p] < v:
                return r + 1
            if l == r:
                return r
            mid = (l + r) // 2
            lf = FirstLarger(v, p * 2, l, mid)
            if lf <= mid:
                return lf
            return FirstLarger(v, p * 2 + 1, mid + 1, r)
        
        Build(1, 0, n - 1)
        res = 0
        for x in fruits:
            pos = FirstLarger(x, 1, 0, n - 1)
            if pos == n:
                res += 1
            else:
                Assign(pos, 0, 1, 0, n - 1)
        return res



            
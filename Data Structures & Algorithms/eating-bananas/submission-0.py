class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        while left < right:
            k = (left + right) // 2
            s = 0
            for n in piles:
                s += math.ceil(n / k)
            if s <= h:
                right = k
            else:
                left = k + 1
        return left

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        stones.sort()
        while len(stones)>1:
            stones.sort()
            val=stones.pop()-stones.pop()
            if val:
                stones.append(val)

        return stones[0] if stones else 0

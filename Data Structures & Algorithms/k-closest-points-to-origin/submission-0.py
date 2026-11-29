class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        ans=[]
        for x,y in points:
            val=x**2+y**2
            ans.append((val,[x,y]))
        
        ans.sort()

        return [point for dist,point in ans[:k]]


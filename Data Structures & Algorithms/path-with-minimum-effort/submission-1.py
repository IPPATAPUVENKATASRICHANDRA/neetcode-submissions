class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        
        # dirs=[(0,1),(1,0),(0,-1),(-1,0)]

        # minheap=[[0,0,0]]
        # visit=set()

        # while minheap:
        #     diff,r,c=heapq.heappop(minheap)

        #     if (r,c) in minheap:
        #         continue
        #     visit.add((r,c))
        #     if r==len(heights)-1 and c==len(heights[0])-1:
        #         return diff
            
        #     for dr,dc in dirs:
        #         nr,nc=r+dr,c+dc
        #         if nr<0 or nc<0 or nr>=len(heights) or nc>=len(heights[0]) or (nr,nc) in visit:
        #             continue
                
        #         newdiff=max(diff,abs(heights[r][c]-heights[nr][nc]))

        #         heapq.heappush(minheap,[newdiff,nr,nc])
            
        # return 0
        ROWS, COLS = len(heights), len(heights[0])
        minHeap = [[0, 0, 0]]  # [diff, row, col]
        visit = set()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while minHeap:
            diff, r, c = heapq.heappop(minHeap)

            if (r, c) in visit:
                continue

            visit.add((r, c))

            if (r, c) == (ROWS - 1, COLS - 1):
                return diff

            for dr, dc in directions:
                newR, newC = r + dr, c + dc
                if (
                    newR < 0 or newC < 0 or
                    newR >= ROWS or newC >= COLS or
                    (newR, newC) in visit
                ):
                    continue

                newDiff = max(diff, abs(heights[r][c] - heights[newR][newC]))
                heapq.heappush(minHeap, [newDiff, newR, newC])

        return 0
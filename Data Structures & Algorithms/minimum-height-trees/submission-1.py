class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        
        adj=[[] for _ in range(n)]

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        def bfs(node):
            q=deque()
            visit=set()
            q.append((node,0))
            visit.add(node)
            maxheight=0
            while q:
                no,val=q.pop()  
                maxheight=max(maxheight,val)
                for neigh in adj[no]:
                    if neigh not in visit:
                        visit.add(neigh)
                        q.append((neigh,val+1))

            return maxheight
        
        minheight=float('inf')
        res=[]
        for i in range(n):
            cur=bfs(i)
            if cur==minheight:
                res.append(i)
            elif cur<minheight:
                res=[i]
                minheight=cur
        return res


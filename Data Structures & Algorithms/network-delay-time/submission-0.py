class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        adj=defaultdict(list)

        for u,v,d in times:
            adj[u].append((v,d))
        

        val_store={i:float('inf') for i in range(1,n+1)}

        def dfs(node,t):
            if t>=val_store[node]:
                return 
            
            val_store[node]=t
            for neigh,dis in adj[node]:
                dfs(neigh,t+dis)
            
        
        dfs(k,0)

        ans=max(val_store.values())

        return ans if ans<float('inf') else -1
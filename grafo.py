from collections import deque
import heapq

class Graph:
    """
    Lista de adjacência.
    BFS/DFS: O(V+E). Dijkstra: O(E log V) com heap.
    """
    def __init__(self):
        self.adj = {}  # v -> list[(w, peso)]

    def add_vertex(self, v):
        if v not in self.adj: self.adj[v] = []

    def add_edge(self, u, v, w=1, undirected=True):
        self.add_vertex(u); self.add_vertex(v)
        self.adj[u].append((v, w))
        if undirected: self.adj[v].append((u, w))

    def bfs(self, s):
        vis, q, ordem = {s}, deque([s]), []
        while q:
            u = q.popleft(); ordem.append(u)
            for v,_ in self.adj.get(u, []):
                if v not in vis: vis.add(v); q.append(v)
        return ordem

    def dfs(self, s):
        vis, st, ordem = set(), [s], []
        while st:
            u = st.pop()
            if u in vis: continue
            vis.add(u); ordem.append(u)
            for v,_ in reversed(self.adj.get(u, [])):
                if v not in vis: st.append(v)
        return ordem

    def dijkstra(self, s, t=None):
        dist = {s: 0}
        prev = {}
        pq = [(0, s)]
        while pq:
            d, u = heapq.heappop(pq)
            if d != dist.get(u, float("inf")): continue
            if t is not None and u == t: break
            for v, w in self.adj.get(u, []):
                nd = d + w
                if nd < dist.get(v, float("inf")):
                    dist[v] = nd; prev[v] = u
                    heapq.heappush(pq, (nd, v))
        return dist, prev

    def shortest_path(self, s, t):
        dist, prev = self.dijkstra(s, t)
        if t not in dist: return float("inf"), []
        path = [t]
        while path[-1] != s:
            path.append(prev[path[-1]])
        path.reverse()
        return dist[t], path

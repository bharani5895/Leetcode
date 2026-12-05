import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))

        inf = 10**9
        dist = [inf] * (n + 1)
        dist[k] = 0

        pq = [(0, k)]

        while pq:
            curr_dist, u = heapq.heappop(pq)
            if curr_dist > dist[u]:
                continue

            for v, w in adj[u]:
                new_dist = curr_dist + w
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    heapq.heappush(pq, (new_dist, v))

        ans = 0
        for node in range(1, n + 1):
            if dist[node] == inf:
                return -1
            if dist[node] > ans:
                ans = dist[node]

        return ans
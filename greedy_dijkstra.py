# greedy_dijkstra.py
import sys
import heapq
# IMPORT FORMATTERS HERE
from formatters import print_section_header, print_dijkstra_table

def dijkstra(adj, src):
    V = len(adj)
    pq = []
    dist = [sys.maxsize] * V
    dist[src] = 0
    heapq.heappush(pq, (0, src))
    
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist

def run_dijkstra():
    src = 0
    adj = [
        [(1, 4), (2, 8)],
        [(0, 4), (4, 6), (2, 3)],
        [(0, 8), (3, 2), (1, 3)],
        [(2, 2), (4, 10)],
        [(1, 6), (3, 10)]
    ]
    
    # USE FORMATTERS HERE
    print_section_header("Problem 1: Dijkstra's Shortest Path")
    result = dijkstra(adj, src)
    print_dijkstra_table(src, result)

if __name__ == "__main__":
    run_dijkstra()
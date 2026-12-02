import heapq

# Campus Navigator: Dijkstra (greedy shortest path)
# Graph from the lecture: buildings A..F, edge = walking minutes
NAMES = {
    "A": "Server Room A",
    "B": "Library B",
    "C": "Lecture Hall C",
    "D": "Lab D",
    "E": "Cafeteria E",
    "F": "Gate F",
}

EDGES = [
    ("A", "B", 4),
    ("A", "C", 3),
    ("B", "C", 2),
    ("C", "D", 5),
    ("D", "E", 2),
    ("E", "F", 3),
]


def build_graph(edges):
    graph = {}
    for u, v, w in edges:
        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, []).append((u, w))
    return graph


def dijkstra(graph, start):
    dist = {node: float("inf") for node in graph}
    prev = {node: None for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    done = set()
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)  # settled: never changes again
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, prev


def get_path(prev, target):
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]


def main():
    graph = build_graph(EDGES)
    print("Buildings:")
    for k in sorted(NAMES):
        print(" ", k, "=", NAMES[k])

    start = input("From (A-F, Enter for A): ").strip().upper() or "A"
    target = input("To (A-F, Enter for F): ").strip().upper() or "F"
    if start not in graph or target not in graph:
        print("Unknown building")
        return

    dist, prev = dijkstra(graph, start)
    path = get_path(prev, target)
    print()
    print("Shortest path:", " -> ".join(path))
    print("Names:", " -> ".join(NAMES[p] for p in path))
    print("Total time:", dist[target], "minutes")
    print()
    print("Distances from", start)
    for node in sorted(dist):
        print(" ", node, dist[node])


if __name__ == "__main__":
    main()
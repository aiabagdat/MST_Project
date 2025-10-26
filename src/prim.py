import heapq
import time

def prim(graph):
    start_time = time.time()

    nodes = list(graph.keys())
    mst = []
    visited = {node: False for node in nodes}
    min_heap = [(0, nodes[0], None)]  # (weight, start, end)
    operations_count = 0

    while min_heap:
        weight, start, end = heapq.heappop(min_heap)
        operations_count += 1  # Count operations

        if visited[start]:
            continue

        visited[start] = True
        if end is not None:
            mst.append((end, start, weight))  # Add edge to MST

        for neighbor, edge_weight in graph[start]:
            if not visited[neighbor]:
                heapq.heappush(min_heap, (edge_weight, neighbor, start))  # Add neighbors to the heap

    execution_time = (time.time() - start_time) * 1000  # Execution time in milliseconds
    return mst, execution_time, operations_count


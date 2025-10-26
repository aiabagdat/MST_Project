import time

class DisjointSet:
    def __init__(self, nodes):
        self.parent = {node: node for node in nodes}
        self.rank = {node: 0 for node in nodes}

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])  # Path compression
        return self.parent[node]

    def union(self, node1, node2):
        root1 = self.find(node1)
        root2 = self.find(node2)

        if root1 != root2:
            # Union by rank
            if self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            elif self.rank[root1] < self.rank[root2]:
                self.parent[root1] = root2
            else:
                self.parent[root2] = root1
                self.rank[root1] += 1
            return True
        return False

def kruskal(graph):
    start_time = time.time()

    edges = []
    for node, neighbors in graph.items():
        for neighbor, weight in neighbors:
            edges.append((weight, node, neighbor))

    edges.sort()  # Sort edges by weight

    mst = []
    ds = DisjointSet(graph.keys())
    operations_count = 0

    for weight, node1, node2 in edges:
        if ds.union(node1, node2):
            mst.append((node1, node2, weight))
        operations_count += 1

    execution_time = (time.time() - start_time) * 1000  # Execution time in milliseconds
    return mst, execution_time, operations_count


# Report: Optimization of a City Transportation Network (Minimum Spanning Tree)

## 1. Introduction

In this project, we applied two algorithms — **Prim’s Algorithm** and **Kruskal’s Algorithm** — to solve the problem of optimizing a city's transportation network. The task was to determine the minimum set of roads (edges) that connect all city districts (vertices) with the lowest possible total construction cost. Both algorithms were implemented to find the **Minimum Spanning Tree (MST)** of the given graphs.

## 2. Problem Description

The transportation network of the city is modeled as a **weighted undirected graph**, where:

- Vertices represent city districts.
- Edges represent potential roads.
- The weight of each edge represents the cost of constructing the road.

### Goal

- Connect all districts such that:
  - Each district is reachable from any other district.
  - The total construction cost is minimized.

## 3. Algorithms Used

### 3.1 Prim’s Algorithm

Prim's algorithm starts with an arbitrary vertex and adds edges to the Minimum Spanning Tree (MST) by choosing the minimum weight edge that connects a visited vertex to an unvisited vertex. It uses a priority queue (min-heap) to efficiently choose the next minimum weight edge.

### 3.2 Kruskal’s Algorithm

Kruskal’s algorithm sorts all the edges by weight and adds them one by one to the MST, as long as they don't form a cycle. The **Union-Find** data structure (Disjoint Set Union) is used to efficiently check and manage the merging of connected components.

## 4. Results

Here are the results of running both algorithms on two different graphs, based on the actual output generated:

| Graph ID | Algorithm | MST Edges                                    | Total Cost | Operations Count | Execution Time (ms) |
|----------|-----------|----------------------------------------------|------------|------------------|---------------------|
| 1        | Prim      | [("A", "C", 3), ("C", "B", 2), ("B", "D", 5), ("D", "E", 6)] | 16         | 8                | 0.0122              |
| 1        | Kruskal   | [("B", "C", 2), ("A", "C", 3), ("B", "D", 5), ("D", "E", 6)] | 16         | 14               | 0.1862              |
| 2        | Prim      | [("A", "B", 1), ("B", "C", 2), ("C", "D", 3)]  | 6          | 6                | 0.0048              |
| 2        | Kruskal   | [("A", "B", 1), ("B", "C", 2), ("C", "D", 3)]  | 6          | 10               | 0.0131              |

## 5. Analysis and Comparison

### 5.1 Correctness

Both algorithms produced the same **Minimum Spanning Tree (MST)** for all the given graphs, which confirms their correctness. The total cost of the MST is identical for both algorithms, as expected.

### 5.2 Efficiency

- **Prim's Algorithm**:
  - For **Graph 1**, **Prim's algorithm** executed in **0.0122 ms** with **8 operations**.
  - For **Graph 2**, it executed in **0.0048 ms** with **6 operations**.
  
- **Kruskal's Algorithm**:
  - For **Graph 1**, **Kruskal's algorithm** executed in **0.1862 ms** with **14 operations**.
  - For **Graph 2**, it executed in **0.0131 ms** with **10 operations**.

### 5.3 Observations

- **Execution Time**: **Prim's Algorithm** performed faster in both graphs, which suggests it is more efficient for smaller graphs and graphs with a dense structure.
- **Operations Count**: **Prim’s Algorithm** also required fewer operations in both cases, indicating that it might perform fewer steps to compute the MST compared to Kruskal’s Algorithm.
- **Kruskal's Algorithm** is slower due to the need to sort the edges and handle the union-find operations.

## 6. Conclusion

- **Prim’s Algorithm**: It is more efficient for **dense graphs** as it reduces the number of operations and execution time. It is a good choice when the graph is represented in an adjacency list.
- **Kruskal’s Algorithm**: It works well for **sparse graphs** where edge sorting is more effective. It’s generally faster for graphs with fewer edges.

### Which Algorithm to Choose:
- For **dense graphs** or graphs with more vertices, **Prim’s Algorithm** is preferable because of its lower time complexity and fewer operations.
- For **sparse graphs**, **Kruskal’s Algorithm** may be more efficient.

## 7. References

1. [Prim’s Algorithm on Wikipedia](https://en.wikipedia.org/wiki/Prim%27s_algorithm)
2. [Kruskal’s Algorithm on Wikipedia](https://en.wikipedia.org/wiki/Kruskal%27s_algorithm)
3. [Disjoint-Set Data Structure](https://en.wikipedia.org/wiki/Disjoint-set_data_structure)



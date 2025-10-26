import unittest
from src.prim import prim
from src.kruskal import kruskal
import json

class TestMSTAlgorithms(unittest.TestCase):
    def setUp(self):
        with open('input/input.json') as f:
            self.graphs = json.load(f)['graphs']

    def test_prim(self):
        for graph in self.graphs:
            mst, exec_time, ops_count = prim(self.build_graph(graph))
            total_cost = sum(edge[2] for edge in mst)
            self.assertEqual(total_cost, graph['expected_cost'])
            self.assertGreater(exec_time, 0)

    def test_kruskal(self):
        for graph in self.graphs:
            mst, exec_time, ops_count = kruskal(self.build_graph(graph))
            total_cost = sum(edge[2] for edge in mst)
            self.assertEqual(total_cost, graph['expected_cost'])
            self.assertGreater(exec_time, 0)

    def build_graph(self, graph_data):
        graph = {node: [] for node in graph_data['nodes']}
        for edge in graph_data['edges']:
            graph[edge['from']].append((edge['to'], edge['weight']))
            graph[edge['to']].append((edge['from'], edge['weight']))  # Undirected graph
        return graph

if __name__ == '__main__':
    unittest.main()


from prim import prim
from kruskal import kruskal
from utils import save_results
import json

def generate_results():
    # Чтение входных данных из файла input.json
    with open('../input/input.json') as f:

        graphs = json.load(f)['graphs']

    results = []

    # Для каждого графа в входных данных запускаем алгоритмы Прима и Краскала
    for graph in graphs:
        mst_prim, exec_time_prim, ops_count_prim = prim(build_graph(graph))
        mst_kruskal, exec_time_kruskal, ops_count_kruskal = kruskal(build_graph(graph))

        results.append({
            "graph_id": graph["id"],
            "prim": {
                "mst_edges": mst_prim,
                "total_cost": sum(edge[2] for edge in mst_prim),
                "operations_count": ops_count_prim,
                "execution_time_ms": exec_time_prim
            },
            "kruskal": {
                "mst_edges": mst_kruskal,
                "total_cost": sum(edge[2] for edge in mst_kruskal),
                "operations_count": ops_count_kruskal,
                "execution_time_ms": exec_time_kruskal
            }
        })
    
    # Сохранение результатов в файл output.json
    save_results(results)

# Преобразует данные о графе из формата JSON в словарь
def build_graph(graph_data):
    graph = {node: [] for node in graph_data['nodes']}
    for edge in graph_data['edges']:
        graph[edge['from']].append((edge['to'], edge['weight']))
        graph[edge['to']].append((edge['from'], edge['weight']))  # Неориентированный граф
    return graph

# Запуск генерации результатов
if __name__ == '__main__':
    generate_results()


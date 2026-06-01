from collections import defaultdict


class KnowledgeGraph:
    """
    Stores graph as adjacency list:
    {
        "Python": [("created_by", "Guido")]
    }
    """

    def __init__(self):
        self.graph = defaultdict(list)

    def add_relation(self, source, relation, target):
        self.graph[source].append((relation, target))

    def get_neighbors(self, node):
        return self.graph.get(node, [])

    def show_graph(self):
        print("\n===== KNOWLEDGE GRAPH =====\n")
        for source, edges in self.graph.items():
            for relation, target in edges:
                print(f"{source} --{relation}--> {target}")
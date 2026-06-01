class QueryEngine:
    """
    Query the graph for direct relations.
    Example:
        query("Python", "created_by") -> ["Guido"]
    """

    def __init__(self, graph):
        self.graph = graph

    def query(self, source, relation):
        results = []

        for rel, target in self.graph.get_neighbors(source):
            if rel == relation:
                results.append(target)

        return results if results else None
from collections import deque


class GraphTraversal:
    """
    BFS and path finding on the graph.
    """

    def __init__(self, graph):
        self.graph = graph

    def bfs(self, start):
        visited = set()
        queue = deque([start])

        result = []

        while queue:
            node = queue.popleft()

            if node in visited:
                continue

            visited.add(node)
            result.append(node)

            for _, neighbor in self.graph.get_neighbors(node):
                if neighbor not in visited:
                    queue.append(neighbor)

        return result

    def find_path(self, start, end):
        queue = deque([(start, [start])])
        visited = set()

        while queue:
            current, path = queue.popleft()

            if current == end:
                return path

            visited.add(current)

            for _, neighbor in self.graph.get_neighbors(current):
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))

        return None
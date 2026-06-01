from pipeline import KnowledgeGraphPipeline
from query_engine import QueryEngine
from traversal import GraphTraversal


if __name__ == "__main__":
    text = """
    Python was created by Guido van Rossum.
    Guido van Rossum worked at Google.
    Python supports OOP.
    Elon Musk founded SpaceX.
    """

    # Build graph from text
    pipeline = KnowledgeGraphPipeline()
    pipeline.process_text(text)

    kg = pipeline.get_graph()

    # Show graph
    kg.show_graph()

    # Query engine
    query_engine = QueryEngine(kg)
    print("\n===== QUERY ENGINE =====\n")
    print("Who created Python?")
    print(query_engine.query("Python", "created_by"))

    # Traversal
    traversal = GraphTraversal(kg)
    print("\n===== BFS =====\n")
    print(traversal.bfs("Python"))

    print("\n===== PATH FINDING =====\n")
    print(traversal.find_path("Python", "Google"))
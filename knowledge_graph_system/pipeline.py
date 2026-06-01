from entities import EntityExtractor
from relations import RelationshipExtractor
from graph import KnowledgeGraph


class KnowledgeGraphPipeline:
    """
    Orchestrates the full flow:
    text -> entities -> relations -> graph
    """

    def __init__(self):
        self.entity_extractor = EntityExtractor()
        self.relation_extractor = RelationshipExtractor()
        self.kg = KnowledgeGraph()

    def process_text(self, text):
        sentences = text.split(".")

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            entities = self.entity_extractor.extract_entities(sentence)
            relation_data = self.relation_extractor.extract_relation(sentence)

            print(f"\nSentence: {sentence}")
            print("Entities:", entities)

            if relation_data:
                source, relation, target = relation_data
                print(f"Relation Extracted: ({source}, {relation}, {target})")
                self.kg.add_relation(source, relation, target)

    def get_graph(self):
        return self.kg
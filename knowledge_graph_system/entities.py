import re


class EntityExtractor:
    """
    Simple rule-based entity extractor.
    For interview purposes, this is enough to show the idea.
    """

    def extract_entities(self, text):
        pattern = r'\b[A-Z][a-zA-Z]+\b'
        entities = re.findall(pattern, text)
        return list(set(entities))
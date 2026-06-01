import re


class RelationshipExtractor:
    """
    Rule-based relation extractor.
    Converts sentences into (subject, relation, object).
    """

    def extract_relation(self, sentence):
        sentence = sentence.strip()

        patterns = [
            (r'(.+?) was created by (.+)', "created_by"),
            (r'(.+?) worked at (.+)', "worked_at"),
            (r'(.+?) supports (.+)', "supports"),
            (r'(.+?) founded (.+)', "founded"),
        ]

        for pattern, relation in patterns:
            match = re.search(pattern, sentence, re.IGNORECASE)
            if match:
                source = match.group(1).strip()
                target = match.group(2).strip()
                return source, relation, target

        return None
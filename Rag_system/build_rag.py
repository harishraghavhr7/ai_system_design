import pickle

from embed import build_vocab
from embed import text_to_vector


# read document
with open("document.txt", "r", encoding="utf-8") as f:
    text = f.read()


# chunking
def chunk_text(text, chunk_size=200):

    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):

        chunk = words[i:i + chunk_size]

        chunks.append(" ".join(chunk))

    return chunks


chunks = chunk_text(text)


# create documents
documents = []

for idx, chunk in enumerate(chunks):

    documents.append({
        "id": idx,
        "content": chunk
    })


# build vocabulary
texts = [doc["content"] for doc in documents]

vocab = build_vocab(texts)


# vectors
vectors = []

for text in texts:

    vector = text_to_vector(text, vocab)

    vectors.append(vector)


# save database
db = {
    "vocab": vocab,
    "documents": documents,
    "vectors": vectors
}

with open("vector_store_text.pkl", "wb") as f:
    pickle.dump(db, f)

print("Document RAG built successfully")
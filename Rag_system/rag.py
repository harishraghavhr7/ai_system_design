import pickle
import json
from embed import build_vocab
from embed import text_to_vector
from embed import cosine_similarity


with open("data.json","r") as f:
    documents = json.load(f)


texts=[]

for item in documents:
    combined  = item["title"]+" "+item["content"]
    texts.append(combined)


vocab = build_vocab(texts)


vectors=[]

for text in texts:
    vector = text_to_vector(text,vocab)
    vectors.append(vector)


db={
    "vocab":vocab,
    "documents":documents,
    "vectors":vectors
}
                            
with open("vector_store_txt.pkl","wb") as f:
    pickle.dump(db,f)

print("vector database created successfully")
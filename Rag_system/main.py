import pickle

from embed import text_to_vector
from embed import cosine_similarity


with open("vector_store_text.pkl","rb") as f:
    db=pickle.load(f)

vocab =  db["vocab"]
documents  = db["documents"]
vectors =  db["vectors"]


def retrieve(query,top_k=2):
    query_vector = text_to_vector(query,vocab)
    scores=[]

    for i , vector in enumerate(vectors):
        similarity = cosine_similarity(query_vector , vector)
        scores.append((similarity,i))


    scores.sort(reverse=True)

    results = []

    for score,idx in scores[:top_k]:
        results.append(documents[idx])

    return results


def generate_answer(query , retrieved_docs):
    answer = "question: "+query+"\n\n"

    answer += "Retrieval knowledge:\n\n"

    for doc in retrieved_docs:
       

        answer+="Content: "+doc["content"]+"\n\n"


    answer+="final response"
    return answer



while True:
    query = input("\n ask coding questions: ")

    if query.lower() == "exit":
        break

    retrieved_docs = retrieve(query)

    response = generate_answer(query,retrieved_docs)


    print("\n")
    print(response)
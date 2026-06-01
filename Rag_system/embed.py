import numpy as np
import re


def tokenize(text):
    text=text.lower()
    words=re.findall(r'\bw+\b',text)
    return words

def build_vocab(documents):
    vocab={}
    idx=0

    for doc in documents:
        words=tokenize(doc)

        for word in words:
            if word not in vocab:
                vocab[word]=idx
                idx+=1

    return vocab


def text_to_vector(text,vocab):
    vector=np.zeros(len(vocab))

    words=tokenize(text)

    for word in words:
        if word in vocab:
            vector[vocab[word]]+=1

    return vector


def cosine_similarity(v1,v2):
    dot_product = np.dot(v1,v2)

    norm_v1 = np.linalg.norm(v1)
    norm_v2=np.linalg.norm(v2)

    if norm_v1==0 or norm_v2==0:
        return 0
    

    return dot_product/(norm_v1 * norm_v2)
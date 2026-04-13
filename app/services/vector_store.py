import faiss
import numpy as np
import pickle
import os

dimension=384
index=faiss.IndexFlatL2(dimension)

CHUNK_STORE=[]
INDEX_PATH="faiss_index/index.bin"
CHUNKS_PATH="faiss_index/chunks.pkl"

def save_index():
    os.makedirs("faiss_index",exist_ok=True)
    faiss.write_index(index,INDEX_PATH)
    with open(CHUNKS_PATH,"wb") as f:
        pickle.dump(CHUNK_STORE,f)

def load_index():
    global index,CHUNK_STORE
    if os.path.exists(INDEX_PATH):
        index=faiss.read_index(INDEX_PATH)
    if os.path.exists(CHUNKS_PATH):
        with open(CHUNKS_PATH,"rb") as f:
            CHUNK_STORE=pickle.load(f)

def store_embeddings(embeddings,chunks):
    global CHUNK_STORE
    index.add(np.array(embeddings))  
    CHUNK_STORE.extend(chunks)
    save_index()

def search(query_embedding,k=3):
    D,I=index.search(query_embedding,k)
    return [CHUNK_STORE[i] for i in I[0]]                          
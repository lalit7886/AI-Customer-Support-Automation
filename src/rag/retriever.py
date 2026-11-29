from src.rag.vector_store import pinecone_service
from src.rag.embeddings import embeddings

class retriever:
    def __init__(self):
        pc = pinecone_service()
        embeddings_ = embeddings 
        
    def retrieve(self,query:str):
        query_embedding = self.embeddings_.generate_query_embeddings(query)
        documents = self.pc.retrieve(query_embedding)
        return documents
    
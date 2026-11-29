from src.rag.vector_store import pinecone_service
from src.core.logging import logger
class reRanker:
    def __init__(self):
        self.vector_sotre = pinecone_service()
        self.pc = self.vector_sotre.pc
        
    def reRank_the_result(self,query,retrieved_documents):
        logger.info("Reranking the retrived documents")
        reranked = self.pc.inference.rerank(
        model="bge-reranker-v2-m3",
        query=query,
        documents=[
            {"text": doc.page_content}
            for doc in retrieved_documents
        ],
        top_n=4
    )
        return reranked
from src.rag.ingestion import Document_Ingestion
from src.rag.vector_store import pinecone_service
from src.rag.embeddings import embeddings
from pathlib import Path
from src.core.logging import logger
from src.rag.reranker import reRanker

class Pipeline:
    def __init__(self):
        self.ingestion = Document_Ingestion()
        self.pc_services=pinecone_service()
        self.embedding_model = embeddings()
        self.reranker_=reRanker()
    
    def run_ingestion_pipeline(self, file_path:str):
        file_path=Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"The file doesnt exists.")
        
        if file_path.is_file:
            raise ValueError(f"The file is directory")
        logger.info(f"Starting the pipeline for file {file_path}")
        self.ingestion.start_ingestion()
        
    def run_query_pipeline(self,query:str):
        logger.info("The query pipeline is starting")
        text_result = []
        if not query:
            raise ValueError(f"The query is empty")
        query_embeddings = self.embedding_model.generate_query_embeddings(query)
        result_objects=self.pc_services.similarity_search(query_embeddings)
        re_ranked_=self.reranker_.reRank_the_result(query,result_objects)
        
        reranked_documents = [
        result_objects[result.index]
        for result in re_ranked_.data
    ]

        for result_ in reranked_documents:
            text_result.append(result_.page_content)
        
        return result_
        
        
        
        
        
if __name__ == "__main__":
    p=Pipeline()
    resu=p.run_query_pipeline("What is the starting amount for one accurate entry?")
    print(resu)
        
        
        

        
from pydantic import Field

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Class that manages the settings of the RAG system"""
    lmstudio_URL: str =  "http://127.0.0.1:1234/v1"
    quadrant_URL: str =  "http://localhost:6333"

    embedding_model: str = "text-embedding-embeddinggemma-300m-qat"
    multiVector_model: str = "text-embedding-colbertv2.0"
    tokenizer_model: str = "naver/splade-v3-distilbert"
    sparse_model: str = "naver/splade-v3-distilbert"
    chatLLM: str = "gemma-4-e4b-it-qat"
    
    embedding_dim: int = 768

    k: int = Field(default=10, gt=0) #Documents to retrieve
    hnsw_m: int = Field(default=0, ge=0) 
    batch_size: int = Field(default=32, gt=0) 
    chunk_size: int = Field(default=1024, gt=0)
    chunk_overlap: int = Field(default=10, ge=0)
    max_tokens: int = Field(default=16000, gt=0)

    
settings = Settings()


    

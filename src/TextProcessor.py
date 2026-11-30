import torch
from EmbeddingModel import EmbeddingModel
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from qdrant_client.models import SparseVector

class TextProcessor:
    """Class that handles the processing of text chunks and generating vector representations"""
    def __init__(self, embedding_model, multivector_model, tokenizer_model, sparse_model):
        e = EmbeddingModel(embedding_model, multivector_model, tokenizer_model, sparse_model)

        device = "cuda" if torch.cuda.is_available() else "cpu"

        self.tokenizer = e.getTokenizerModel()
        self.sparse_model = e.getSparseModel()
        self.embedding_model = e.getEmbeddingModel()
        self.multivector_model = e.getMultivectorModel()

    def generate_sparse_vector(self, text: str) -> SparseVector:
        """Generarates and returns the sparse vector representation of a text chunk using the defined tokenizer_model and sparse_model"""
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
        with torch.no_grad():
            logits = self.sparse_model(**inputs).logits
        
        # SPLADE weight calculation: log(1 + ReLU(logits)) pooled across tokens
        weights = torch.max(torch.log(1 + torch.relu(logits)), dim=1).values.squeeze().cpu().numpy()
        
        # Extract non-zero weights
        indices = weights.nonzero()[0]
        
        return SparseVector(
            indices=indices.tolist(),
            values=weights[indices].tolist()
        )

    def generate_dense_vector(self,text):
        """Generates and returns the dense vector representation of a text chunk using the defined embedding_model"""
        return self.embedding_model.embed(text)

    def generate_multivector(self,text):
        """Generates and returns the multivector representation of a text chunk using the defined multivector_model"""
        return self.multivector_model.embed(text)

    def markdown_header_chunking(self,text,chunk_size = 1024, chunk_overlap = 30):
        """Slices a markdown file into chunks of texts according to the Header depth level"""
        markdown_splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on = [
                ("#", "Header 1"),
                ("##", "Header 2"),
                ("###", "Header 3"),
            ]
        )
        md_header_splits = markdown_splitter.split_text(text)

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size, chunk_overlap=chunk_overlap
        )

        chunks = text_splitter.split_documents(md_header_splits)

        return(chunks)

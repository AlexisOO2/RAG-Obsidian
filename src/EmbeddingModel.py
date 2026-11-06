import lmstudio as lms
from transformers import AutoTokenizer, AutoModelForMaskedLM
from qdrant_client.models import SparseVector

class EmbeddingModel():
    def __init__(self):

        self.embedding_model = lms.embedding_model("text-embedding-embeddinggemma-300m-qat")
        self.multivector_model = lms.embedding_model("text-embedding-colbertv2.0") 
        self.tokenizer_model = tokenizer = AutoTokenizer.from_pretrained("naver/splade-v3-distilbert")
        self.sparse_model = AutoModelForMaskedLM.from_pretrained("naver/splade-v3-distilbert")

    def getTokenizerModel(self):
        return self.tokenizer_model

    def getMultivectorModel(self):
        return self.multivector_model

    def getEmbeddingModel(self):
        return self.embedding_model

    def getSparseModel(self):
        return self.sparse_model


import lmstudio as lms
from transformers import AutoTokenizer, AutoModelForMaskedLM
from qdrant_client.models import SparseVector

class EmbeddingModel():
    def __init__(self, embedding_model, multivector_model, tokenizer_model, sparse_model):

        self.embedding_model = lms.embedding_model(embedding_model)
        self.tokenizer_model = AutoTokenizer.from_pretrained(tokenizer_model)
        self.multivector_model = lms.embedding_model(multivector_model) 
        self.sparse_model = AutoModelForMaskedLM.from_pretrained(sparse_model)

    def getTokenizerModel(self):
        return self.tokenizer_model

    def getMultivectorModel(self):
        return self.multivector_model

    def getEmbeddingModel(self):
        return self.embedding_model

    def getSparseModel(self):
        return self.sparse_model

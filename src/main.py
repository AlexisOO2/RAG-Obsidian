from typing import Any
from VectorDBInterface import VectorDBController
from QdrantController import QdrantController
from TextProcessor import TextProcessor
import CorrectionAgent
import os
from dataclasses import dataclass

@dataclass
class Chunk:
    dense: Any
    sparse: Any
    mvec: Any 
    metadata: Any

    def __init__(self, dense_vector, sparse_vector, multivector, metadata):
        self.dense = dense_vector
        self.sparse = sparse_vector
        self.mvec = multivector
        self.metadata = metadata
    

def get_input_documents(source_path):
    file_list = os.listdir(path=source_path)
    file_list = [source_path + "/" + filename for filename in file_list]
    return file_list

def __main__():
    db = QdrantController()
    tp = TextProcessor()

    chunks = []

    payload = []

    file_list = get_input_documents("./Source_Prototype")

    for path in file_list:
        file = open(path, "r")
        text = file.read()
        chunks += tp.markdown_header_chunking(text)
       
    for c in chunks:
        payload.append(Chunk(tp.generate_dense_vector(c.page_content), 
                        tp.generate_sparse_vector(c.page_content),
                        tp.generate_multivector(c.page_content),
                        c.metadata))

    db.upload_batched(payload)



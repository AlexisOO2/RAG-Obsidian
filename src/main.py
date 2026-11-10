from inspect import EndOfBlock
from typing import Any
from pprint import pprint

from qdrant_client.grpc import Query
from torch._higher_order_ops import switch
from VectorDBInterface import VectorDBController
from QdrantController import QdrantController
from TextProcessor import TextProcessor
# import CorrectionAgent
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

def upload_documents(tp, src_folder):
    chunks = []
    payload = []

    file_list = get_input_documents(src_folder)

    for path in file_list:
        file = open(path, "r")
        text = file.read()
        # Falta etapa de preproceso: case folding, lemmatizacion o stemming y/o enrichment
        chunks += tp.markdown_header_chunking(text)
        file.close()

    for c in chunks:
        c.metadata.update({'Original String': c.page_content})

        payload.append(Chunk(tp.generate_dense_vector(c.page_content), 
                        tp.generate_sparse_vector(c.page_content),
                        tp.generate_multivector(c.page_content),
                        c.metadata))

    db.upload_batched(payload)

def search(tp, query):
    query_vector = tp.generate_dense_vector(query)
    query_sparse = tp.generate_sparse_vector(query)

    k = 10
    results = db.search(query_vector, query_sparse, k)

    print(f"\nTop {k} results using hybrid search + RRF chunks for query: '{query}'\n")
    print(len(results.points))

    for i, point in enumerate(results.points, 1):
        payload = point.payload
        print(
            f"{i}. Score: {point.score:.4f}\n"
            f"   Texto: {payload['Original String']}\n"
        ) 
        payload.pop('Original String')
        pprint(payload)

if __name__ == "__main__":
    db = QdrantController()
    tp = TextProcessor()

    command = "Init"

    while command != "exit":
        print("Select which command to run:")
        print("  1.Upload Douments:")
        print("  2.Search Documents:")
        print("  3.Exit")
        command = input("Write Command: ")
        match command:
            case "upload":
                src_folder = "./Source_Prototype"
                src_folder = input("Write Source Folder: ")
                upload_documents(tp, src_folder)
            case "search":
                query = input("Write Query: ")
                search(tp, query)
            case "exit":
                break
            case _:
                pass



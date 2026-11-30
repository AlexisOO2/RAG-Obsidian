import errno
from inspect import EndOfBlock
from re import error
from typing import Any
from pprint import pprint

from config import settings
from qdrant_client.grpc import Query
from VectorDBInterface import VectorDBController
from QdrantController import QdrantController
from TextProcessor import TextProcessor
import argparse

import os
from dataclasses import dataclass

@dataclass
class Chunk:
    """Dataclass that represents a chunk of text and contains it's vector representations"""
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
    """Returns the relative paths for each file stored in source_path"""
    file_list = os.listdir(path=source_path)
    file_list = [source_path + "/" + filename for filename in file_list]
    return file_list

def upload(tp, source):
    """Uploads a folder or file to the vector database"""
    if os.path.exists(source):
        if os.path.isdir(source):
            upload_folder(tp, source)
        elif os.path.isfile(source):
            upload_file(tp,source)
        else:
            print(f"Error with source {source}")
    else:
        print(f"Source {source} doesn't exist")

def upload_file(tp, src_file):
    """Uploads a single file to the vector database"""
    file = open(src_file, "r")
    text = file.read()
    file.close()
    # Falta etapa de preproceso: case folding, lemmatizacion o stemming y/o enrichment
    chunk = tp.markdown_header_chunking(text, chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap)
    
    chunk.metadata.update({'Original String': chunk.page_content})

    payload = Chunk(tp.generate_dense_vector(chunk.page_content), 
                    tp.generate_sparse_vector(chunk.page_content),
                    tp.generate_multivector(chunk.page_content),
                    chunk.metadata)

    db.upload_batched(payload, 1)

def upload_folder(tp, src_folder):
    """Uploads all the files stored in src_folder to the vector database"""
    chunks = []
    payload = []

    file_list = get_input_documents(src_folder)

    for path in file_list:
        file = open(path, "r")
        text = file.read()
        file.close()
        # Falta etapa de preproceso: case folding, lemmatizacion o stemming y/o enrichment
        chunks += tp.markdown_header_chunking(text, chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap)
    

    for c in chunks:
        c.metadata.update({'Original String': c.page_content})

        payload.append(Chunk(tp.generate_dense_vector(c.page_content), 
                        tp.generate_sparse_vector(c.page_content),
                        tp.generate_multivector(c.page_content),
                        c.metadata))

    db.upload_batched(payload, batch_size=settings.batch_size)

def search(tp, query):
    """Does a query search in the vector database"""
    query_vector = tp.generate_dense_vector(query)
    query_sparse = tp.generate_sparse_vector(query)

    k = settings.k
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
    db = QdrantController(hnsw_m=settings.hnsw_m,
                          embedding_dim=settings.embedding_dim)
    tp = TextProcessor(settings.embedding_model, settings.multiVector_model, settings.tokenizer_model, settings.sparse_model)

    operation = "pass"

    parser = argparse.ArgumentParser(prog='MyRAG', usage='%(prog)s op args')
    parser.add_argument('op', help='Operation to perform [upload, search, chat (TO-DO) ]')
    parser.add_argument('args', nargs='*', help='Operation Arguments [Files to Upload, Search Query]')

    args = parser.parse_args()

    operation = args.op

    op_args = args.args

    match operation:
        case "upload":
            for source in op_args:
                upload(tp,source)
        case "search":
            query = op_args[0]
            search(tp, query)
        case _:
            pass



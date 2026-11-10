from VectorDBInterface import VectorDBController
from qdrant_client import QdrantClient, models
from qdrant_client.models import VectorParams, Distance, PointStruct

#TODO: Crear un param object con los parámetros que necesita conocer Qdrant, dimensiones, distancia, m, ...

class QdrantController(VectorDBController):
    def __init__(self,collection_name: str="RAG Collection", qdrant_url: str="http://localhost:6333"):
        self.collection_name = collection_name
        self.qClient = QdrantClient(url=qdrant_url)
        self.vectors_config ={
                    "dense": models.VectorParams(size=768, distance=Distance.COSINE),
                    "multivector": models.VectorParams(
                        size=768,
                        distance=models.Distance.COSINE,
                        multivector_config=models.MultiVectorConfig(
                            comparator=models.MultiVectorComparator.MAX_SIM
                        ),
                        hnsw_config=models.HnswConfigDiff(m=0),
                    )
                }
        self.sparse_vectors_config={"sparse": models.SparseVectorParams()}
        self.create_collection()

        print("-"*25)
        print("Initialized qdrant with:")
        print("Collection Name:", collection_name)
        print("Qdrant URL:", qdrant_url)
        print("-"*25)

    def create_collection(self):
        name = self.collection_name
        if self.qClient.collection_exists(collection_name=name):
            print("La colección con nombre \"", name, "\" ya existe")
        else:
            self.qClient.create_collection(collection_name = name, 
                                           vectors_config = self.vectors_config,
                                           sparse_vectors_config = self.sparse_vectors_config)

    def upload_batched(self, chunks, batch_size=32):
        total_chunks = len(chunks) 
        for i in range(0, total_chunks, batch_size):
            batch_chunks = chunks[i : i + batch_size]
            points = []
            
            for j, chunk in enumerate(batch_chunks):
                point_id = i + j
                
                points.append(
                    models.PointStruct(
                        id=point_id,
                        payload=chunk.metadata,
                        vector={
                            "dense": chunk.dense,
                            "sparse": chunk.sparse, 
                            "multivector": chunk.mvec,
                        }
                    )
                )
            
            self.qClient.upload_points(
                collection_name=self.collection_name,
                points=points,
                wait=True
            )
            print(f"Procesados {min(i + batch_size, total_chunks)} / {total_chunks} puntos")
    
    def search(self, query_dense, query_sparse, k=10):
        results = self.qClient.query_points(
            collection_name=self.collection_name,
            prefetch = [
                models.Prefetch(
                    query=query_dense,
                    using="dense",
                    limit=k,
                    ),
                models.Prefetch(
                    query=query_sparse,
                    using="sparse",
                    limit=k,
                    ),
                ],
            query=models.FusionQuery(fusion=models.Fusion.RRF),
            limit=k,
            with_payload=True,
            # query_filter = models.Filter(
            #     must=[
            #         models.FieldCondition(key="len", range=models.Range(gte=6))
            #     ]
            # )
        )

        return results

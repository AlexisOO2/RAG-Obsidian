from abc import ABC, abstractmethod

class VectorDBController(ABC):
    """Interface for Vector DataBase Controller"""

    @abstractmethod
    def __init__(self) -> None:
        pass

    @abstractmethod
    def upload_batched(self, chunks, batch_size) -> None:
        pass

    @abstractmethod
    def search(self, query_dense, query_sparse, k):
        pass

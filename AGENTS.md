# AGENTS.md

RAG prototype for personal Obsidian notes (Spanish). Pipeline: markdown → header-based chunks → dense/sparse/multivector embeddings → Qdrant. No tests, CI, or linter; verification is running the pipeline against local services. Comments and prints are in Spanish — match that style when editing.

## Running

- `pip install -r requirements.txt` (unpinned; torch is heavy).
- Modules import each other by bare name (`from VectorDBInterface import ...`) with no package/`__init__.py`, so `src/` must be on the path. The pipeline reads documents from `./Source_Prototype` relative to cwd, so run from the repo root:
  ```bash
  PYTHONPATH=src python -c "import main; main.__main__()"
  ```
- `python src/main.py` does nothing: the entry logic is a function named `__main__()` that is never called (no `if __name__ == ...`).

## Required local services (all must be up)

- Qdrant at `http://localhost:6333`, storage dir `qdrant_storage/` (gitignored). No startup script in the repo.
- LM Studio at `http://127.0.0.1:1234/v1` with these models loaded:
  - `text-embedding-embeddinggemma-300m-qat` — dense embeddings, 768-dim (`EmbeddingModel.py`)
  - `text-embedding-colbertv2.0` — multivector/ColBERT (`EmbeddingModel.py`)
  - `gemma-4-e4b-it-qat` — LLM for `CorrectionAgent.py` only
- HuggingFace access at runtime: sparse model `naver/splade-v3-distilbert` is downloaded via transformers/torch.

## Architecture (src/)

- Pipeline in `main.py`: files from `Source_Prototype/` → `TextProcessor.markdown_header_chunking` (MarkdownHeaderTextSplitter + RecursiveCharacterTextSplitter, 1024 chars / 30 overlap) → three vectors per chunk → batch upload to Qdrant collection `"RAG Collection"` → dense search.
- `VectorDBInterface.VectorDBController` is an ABC; `QdrantController` is the only implementation (collection setup + upload + search).
- `TextProcessor` — chunking + all three embedding models. `EmbeddingModel` — loads LM Studio and HF models.
- `CorrectionAgent.py` — standalone LangGraph spelling-correction agent, not wired into main; interactive `input()` loop.
- `Prototipo.ipynb` — original exploratory notebook; code overlaps with src/. The pre-existing Qdrant collection in storage is `prototype_collection`, from the notebook era.

## Gotchas

- Point IDs are sequential ints starting at 0 on every run (`QdrantController.upload_batched`) — re-running main.py overwrites previously uploaded points instead of appending.
- `QdrantController.search()` queries with `using="semantic"`, but the collection defines vectors named `"dense"`/`"sparse"`/`"multivector"` — verify before trusting search results.
- `README.md` is not documentation; it's a Spanish experimental TODO list (chunking strategies, models to try). Treat it as roadmap/intent.
- Input documents live in `Source_Prototype/` (.md notes); add files there for testing.
- GPU is AMD with PyTorch ROCm (per notebook): the `cuda` interface works as-is, so `torch.cuda.is_available()` in `TextProcessor.py` is the intended device check — don't assume NVIDIA-only.

# Suggestions

Personal RAG prototype for studying university notes (.md + PDFs). Two goals: (1) a working study chatbot, (2) hands-on experience with LangGraph, vector databases, design patterns, and Python as project discipline. Prioritized by effort-to-value; every phase keeps the project runnable and verifiable.

- **Part 1** — Project & RAG roadmap (what to build)
- **Part 2** — Python craft: from scripts to project (how to structure it)
- **Part 3** — Coding with AI assistants (OpenCode + local model)
- **TODO list** — phased checklist combining all of the above, in order

---

## Part 1 — Project & RAG roadmap

### 1. Close the loop: build the actual chatbot (highest priority)

The pipeline currently ends at printing top-10 search results — there is no generation step yet, and that's the core of the goal. Next milestone: a small LangGraph RAG graph:

`query → retrieve (Qdrant top-k) → stuff chunks into prompt → LLM (gemma via LM Studio) → answer with chunk citations`

Keep it to 2–3 nodes; add a router node (answer vs. "I don't know") later as an experiment. This is where you'll actually learn LangGraph (state, nodes, conditional edges), well beyond the toy CorrectionAgent.

### 2. Fix runtime blockers first (cheap, unblocks everything)

- Point IDs restart at 0 every run → re-runs silently overwrite points. Fix: (a) drop + recreate the collection each run, or (b) deterministic IDs like `sha1(filename + chunk_text)` — dedupes and enables incremental indexing later.
- Give `main.py` a real entrypoint (`if __name__ == "__main__":`) instead of the never-called `__main__()` function.

### 3. PDF support

Start prototype-simple: extract text with **pymupdf** or **pdfplumber**, then fall back to plain `RecursiveCharacterTextSplitter` (lecture PDFs have no markdown headers). Keep `.md` and PDF pipelines separate per README intent, distinguished via metadata (`source_type`). ColPali for visual/scanned slides is a later experiment — don't block the text path on it.

### 4. Design patterns mapped to your experiments (don't over-engineer)

The README's "try X + Y" list is exactly where patterns pay off:

- **Strategy**: chunking as an interface (`Chunker`) with `HeaderChunker`, `SemanticChunker`, `SlidingWindowChunker` — selected by config. Serves the paragraph/semantic/sliding-window experiments without code edits each time.
- **Factory + config**: `EmbeddingModel.py` hardcodes model names; move them to a config file so switching embedding/rerank/LLM combos is a one-line change. The pattern that most directly serves the experiment list.
- **Singleton**: model loading is slow — a lazy singleton for `TextProcessor`/models avoids reloading per run. Note: Python module imports already give this de-facto; don't force the pattern where it fights the language.

Right ceiling for a personal project: one ABC per seam (you already have `VectorDBController`), config-driven selection, no DI frameworks or repository patterns.

### 5. Retrieval upgrades with the best effort-to-value ratio

- **You're storing sparse vectors but never using them.** Qdrant supports hybrid dense+sparse fusion in a single query (`query_points` with multiple queries + score fusion). Probably the biggest retrieval win for notes, and it's mostly config.
- **Two-stage rerank**: retrieve top-50 → rerank to top-10 (README already lists Gemma rerank as an experiment); natural second graph node.
- **Enrich chunk metadata** with the header hierarchy (H1/H2/H3 path) — already captured in chunking; use it for prompt context and citations, which matters a lot for study notes.

### 6. Conversation history

Idiomatic answer that doubles as LangGraph experience: **LangGraph checkpointer + SQLite** (`SqliteSaver`). Session persistence almost for free, and it's the pattern you'll see in production RAG code too.

### 7. Verification: a tiny eval harness instead of unit tests

For a prototype this beats test suites: fixed list of ~10–20 study questions with expected source files (you already have "Dijkstra"), run retrieval, check recall@k. Every experiment — chunking strategy, hybrid vs dense-only, rerank on/off — becomes comparable against the same set. Also print chunk boundaries once to eyeball whether header splitting is cutting notes sensibly.

### 8. Minor hygiene

- `TextProcessor` embeds chunks one at a time → batch them; LM Studio handles batches and this cuts indexing time significantly.
- `CorrectionAgent.py` instantiates the LLM and compiles the graph at import time → move into functions so importing doesn't require LM Studio up.
- The `Chunk` dataclass in `main.py` has a hand-written `__init__` shadowing the generated one; plain fields would do.

---

## Part 2 — Python craft: from scripts to project

Script Python is top-to-bottom, globals, and `print`. Project Python is structure, boundaries, and tooling. Each item below is anchored to current code in this repo.

### 1. Turn `src/` into a real package

Flat modules with bare sibling imports (`from VectorDBInterface import ...`) work only because of sys.path luck — that's script layout. Project way: one named package, absolute imports from there. Suggested prototype-scale layout (don't go deeper):

```
src/rag/            # single package
  __init__.py
  cli.py            # entry point + subcommands
  config.py         # settings
  chunking/         # Chunker interface + strategies
  embeddings/       # EmbeddingModel, TextProcessor
  vector_db/        # VectorDBController ABC + QdrantController
  agents/           # CorrectionAgent, RAG chat graph
tests/
```

Benefits: IDE support, no PYTHONPATH tricks, importable from tests.

### 2. Real entrypoint and CLI

Replace the never-called `__main__()` with `def main(): ...` + `if __name__ == "__main__": main()`. Add subcommands as it grows — `index`, `search "Dijkstra"`, `chat` — argparse is enough (stdlib); typer if you want nicer DX. This also kills the cwd fragility (`./Source_Prototype`).

### 3. Configuration with pydantic

Hardcoded values scattered around: model names, URLs (localhost:6333, 127.0.0.1:1234), chunk size/overlap, collection name, k. Pydantic is already in requirements → a `Settings` model with defaults + env-var overrides (`pydantic-settings`). One place to switch embedding/rerank/LLM combos (serves the README experiment list).

### 4. Type hints as a project habit

Almost none today; `Chunk` is all `Any`. Annotate everything: signatures, payloads. Add mypy in the dev loop (`mypy src/rag`) — catches real bugs (wrong arg types to qdrant_client) and it's the single most visible "project" signal in Python code.

### 5. Logging instead of print

Dozens of `print(...)` → `logging.getLogger(__name__)` per module; one `logging.basicConfig(level=...)` in the CLI. Batch progress = INFO, vector dumps = DEBUG. Makes debugging LM Studio/Qdrant calls dramatically easier.

### 6. pathlib and resource management

- `get_input_documents` builds paths by string concatenation (`source_path + "/" + filename`) → `pathlib.Path(source_path) / name`. Also gives you `.glob("*.md")`, `is_file()`, cross-platform safety.
- Files opened without close in main.py → `with open(...) as f:`. General rule: anything with a lifecycle (files, model sessions) gets a context manager or explicit cleanup.

### 7. No import-time side effects

CorrectionAgent instantiates the LLM and compiles its graph at module level → importing it requires LM Studio up. Move construction into functions (`build_correction_agent()`) or lazy init; keep modules importable without services. Same for `EmbeddingModel`: construct on demand, cache after first load (that's your natural singleton seam).

### 8. Startup checks and honest errors

Today a dead Qdrant/LM Studio = raw traceback mid-pipeline. Add `check_services()` at startup that pings both endpoints and fails fast with a clear message ("Qdrant not reachable at http://localhost:6333 — is it running?"). Prototype scale: two HTTP checks + logging; no custom exception hierarchy needed yet.

### 9. Tooling that makes it feel like a project

- `pyproject.toml`: single source of truth for deps + tool config (ruff, mypy, pytest); replaces requirements.txt's role (keep a lockfile for reproducibility).
- Dependency/venv manager: **uv** (fast, modern) or poetry — either way: project-local `.venv`, never system python.
- **Ruff**: linter + formatter in one config block; run on save / pre-commit.
- **pytest** (light): unit-test pure logic only — chunking boundaries, point-ID hashing, config loading. Integration behavior is covered by the eval harness from Part 1. Mock Qdrant/LM Studio clients where needed (`unittest.mock`).

---

## Part 3 — Coding with AI assistants (OpenCode + local model)

Setup: OpenCode with a local Qwen3.8-27B model, 64k context window, Q4 KV cache. Two consequences shape everything below: the **context window is the scarcest resource**, and a weaker-than-frontier model means **verification must be executable, not assumed**.

### 1. Session hygiene — one task per session

With 64k + Q4 KV cache, latency grows with conversation length and quality degrades in long sessions (lost-in-the-middle). Start a fresh session when switching tasks; don't let one balloon past ~50k tokens of history. Don't paste files or notebook outputs into chat — point at paths ("look at `src/QdrantController.py`") and let the agent read on demand. For this small repo, full reads are fine; for bigger codebases, targeted grep first. Keep AGENTS.md lean too — it's injected every session.

### 2. Size tasks to a 27B model, verify with executable checks

- Break refactors into single-module steps the model can reliably finish in one shot, then run ruff/mypy/pytest between steps. The Phase 0 tooling is exactly the safety net for a weaker model — cheap automated checks catch what review might miss.
- Plan-first: have it describe the change before editing (or use OpenCode's plan mode). Rejecting a plan is cheaper than reverting broken code.
- Local models hallucinate library APIs (qdrant_client, langgraph signatures especially). Verify by running, or ask it to read the installed package source in site-packages — same "trust executable sources of truth" principle as AGENTS.md.

### 3. Keep AGENTS.md current — it's your per-session memory

The agent re-reads it every session; that's how you avoid re-explaining the project each time. Update after each phase — especially run commands, which change when moving to the `src/rag` package + CLI. When you and the agent solve a non-obvious wall together (a Qdrant error, a model-loading quirk), add one line so future sessions don't rediscover it.

### 4. OpenCode-specific tactics

- **Subagents for context isolation**: use an explore subagent to survey code — exploration happens in a child session and only the summary returns, keeping the main 64k window clean for actual work. Same local model; you pay time, not money.
- **Small commits between steps** (after each TODO item) → easy revert of bad AI changes, and `git diff` becomes the review step. Ask it to show diffs before big edits.
- Optional: a custom `/check` slash command in `opencode.json` that runs ruff + mypy + pytest — one token instead of typing the verification loop.

### 5. Learning loop (the stated goal)

- You own design decisions; let the model do boilerplate, API plumbing, and test scaffolding. Review every line it writes — with a local model you can't assume "it's probably right."
- Ask *why* on non-obvious choices ("why `MAX_SIM` comparator in QdrantController?", "what does HNSW `m=0` do?") — explaining concepts is where 27B models shine relative to their size.
- Best exercises: you write the spec or test, it implements; or you implement, it critiques. Both directions build skill faster than passive codegen.

### 6. Local-specific gotcha

**VRAM contention**: the RAG pipeline (embeddinggemma + ColBERT + SPLADE) and the coding model share the GPU — don't run index builds mid long agent session; expect slowdowns or OOM.

---

## TODO list

Work top-down; each phase ends with something runnable and verifiable. Check items off as you go.

### Phase 0 — Foundations (Python project structure)

- [ ] Create package `src/rag/` with subpackages (`chunking/`, `embeddings/`, `vector_db/`, `agents/`) + `__init__.py`; move modules; switch to absolute imports
- [x] Replace the never-called `__main__()` in main.py: `def main(): ...` + `if __name__ == "__main__":`
- [ ] Add CLI subcommands (argparse): `index`, `search <query>`, `chat`
- [ ] Create `config.py`: pydantic `Settings` for model names, URLs, chunk size/overlap, collection name, k (+ env overrides via pydantic-settings)
- [ ] Replace `print(...)` with logging: `logging.getLogger(__name__)` per module, one `basicConfig` in the CLI
- [ ] Use `pathlib` in document loading; close files with `with open(...)`
- [ ] Move LLM/graph construction out of CorrectionAgent import time (`build_correction_agent()` or lazy init)
- [ ] Add `check_services()`: ping Qdrant :6333 and LM Studio :1234 at startup, fail fast with a clear message
- [ ] Set up `pyproject.toml` + venv (uv or poetry → `.venv`), ruff config; run mypy over the package

### Phase 1 — Runtime fixes (before building on top)

- [x] `QdrantController.search()`: change `using="semantic"` → `"dense"`
- [ ] Deterministic point IDs: `sha1(filename + chunk_text)` (or drop+recreate collection per run)
- [ ] Batch embedding calls in TextProcessor (LM Studio handles batches)

### Phase 2 — Chatbot core (the RAG loop)

- [ ] LangGraph RAG graph: query → retrieve top-k → stuff chunks into prompt → LLM (gemma via LM Studio) → answer with chunk citations
- [ ] Wire it to the `chat` CLI subcommand
- [ ] Enrich chunk metadata with header hierarchy (H1/H2/H3 path); use in prompt + citations

### Phase 3 — Eval harness + retrieval experiments

- [ ] Golden question set: ~10–20 study questions with expected source files (include "Dijkstra")
- [ ] Recall@k eval script; run it before/after each experiment below
- [ ] Print chunk boundaries once to eyeball header-splitting quality
- [ ] Hybrid dense+sparse search via Qdrant multi-query fusion (sparse vectors already stored, never used)
- [ ] Two-stage rerank: retrieve top-50 → Gemma rerank → top-10 (second graph node)

### Phase 4 — PDF support

- [ ] Text extraction with pymupdf or pdfplumber; `source_type` metadata; separate .md / pdf pipelines
- [ ] Fallback chunker for headerless text (plain RecursiveCharacterTextSplitter)

### Phase 5 — Patterns as experiments begin

- [ ] `Chunker` interface + strategies: `HeaderChunker`, `SemanticChunker`, `SlidingWindowChunker` (selected via config)
- [ ] Factory/config-driven model selection in EmbeddingModel (replace hardcoded names)
- [ ] Lazy singleton for TextProcessor/model loading (cache after first load)

### Phase 6 — Conversation history

- [ ] LangGraph checkpointer + SQLite (`SqliteSaver`); persist chat sessions


# Sugerencias de refactor — gestión de embeddings y tokenizers

Notas para aplicar la reestructuración propuesta (ver conversación del 2026-11-11).
Objetivo: cada embedding se define en un solo lugar, los modelos se cargan bajo demanda,
y la configuración (modelos, dimensiones, chunking) vive en una única fuente de verdad.

## Layout objetivo

```
src/
  config.py                  # PipelineConfig: única fuente de verdad
  embeddings/
    __init__.py              # exports
    base.py                  # Embedding (ABC): name, vector_type, dim, embed_batch()
    dense.py                 # DenseEmbedding            (LM Studio)
    sparse.py                # SpladeSparseEmbedding     (HF + pooling SPLADE)
    multivector.py           # ColbertMultivectorEmbedding (LM Studio)
    registry.py              # EmbeddingRegistry: carga perezosa + caché
    service.py               # EmbeddingService: fachada embed_texts()
  chunking/
    markdown_chunker.py      # MarkdownChunker (sin modelos)
  db/
    qdrant_controller.py     # QdrantController + VectorPoint
  pipeline.py                # Pipeline: composition root (ingest / search)
  main.py                    # solo pegamento CLI
```

## Contenido detallado: `config.py` y `embeddings/__init__.py`

### `config.py` — única fuente de verdad para la configuración

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class PipelineConfig:
    """Configuración central del pipeline.

    Aquí se declaran los modelos, dimensiones y parámetros una sola vez;
    el resto de las piezas (embeddings, Qdrant, chunking) lee de aquí.
    """
    # Modelos
    dense_model_name: str = "text-embedding-embeddinggemma-300m-qat"
    multivector_model_name: str = "text-embedding-colbertv2.0"
    sparse_model_repo: str = "naver/splade-v3-distilbert"

    # Dimensiones (compartidas por embeddings y configuración de Qdrant)
    dense_dim: int = 768
    multivector_dim: int = 768

    # Chunking
    chunk_size: int = 1024
    chunk_overlap: int = 30

    # Base de datos
    collection_name: str = "RAG Collection"
    qdrant_url: str = "http://localhost:6333"
```

Cada valor que hoy está hardcodeado en algún sitio tiene una única casa aquí,
con un consumidor claro:

| Campo | Lo lee |
|---|---|
| `dense_model_name` | `DenseEmbedding` (vía builder del registry) |
| `multivector_model_name` | `ColbertMultivectorEmbedding` |
| `sparse_model_repo` | `SpladeSparseEmbedding` |
| `dense_dim`, `multivector_dim` | **Ambos**: las clases de embedding *y* `QdrantController.vectors_config` — hoy este valor está duplicado como número mágico en dos archivos |
| `chunk_size`, `chunk_overlap` | `MarkdownChunker` (hoy defaults hardcodeados en `TextProcessor.markdown_header_chunking`) |
| `collection_name`, `qdrant_url` | `QdrantController` (hoy defaults del constructor) |

Decisiones de diseño:

- **Dataclass con valores por defecto** → `PipelineConfig()` funciona sin argumentos,
  se conserva el comportamiento actual de "simplemente ejecutar". Sigue siendo posible
  sobreescribir por ejecución: `PipelineConfig(qdrant_url="http://otro-host:6333")`.
- **`frozen=True`** → inmutable una vez creada. Se pasa a varias piezas; congelarla
  evita mutaciones accidentales y permite compartir el objeto con seguridad.
- **Solo datos, sin lógica** — el registry construye modelos a partir de ella y el
  controller lee dimensiones de ella. Si cambia el modelo denso a uno de 1024 dims,
  se cambian `dense_model_name` y `dense_dim` aquí y nada más.

Extenderlo es mecánico: un embedding nuevo = añadir sus campos (nombre + dim) aquí,
registrarlo en `EmbeddingRegistry._builders` y añadir su entrada en
`QdrantController.vectors_config`. Si la configuración crece (valores por entorno),
se puede añadir un loader que lea YAML/JSON hacia este mismo dataclass — para el
tamaño del prototipo, los defaults bastan.

### `embeddings/__init__.py` — API pública del paquete

```python
"""Paquete de embeddings: un objeto por modelo + registro y servicio."""

from .base import Embedding
from .dense import DenseEmbedding
from .sparse import SpladeSparseEmbedding
from .multivector import ColbertMultivectorEmbedding
from .registry import EmbeddingRegistry
from .service import EmbeddingService

__all__ = [
    "Embedding",
    "DenseEmbedding",
    "SpladeSparseEmbedding",
    "ColbertMultivectorEmbedding",
    "EmbeddingRegistry",
    "EmbeddingService",
]
```

Dos funciones:

1. **Hace de `embeddings/` un paquete regular**, para que imports como
   `from embeddings.registry import EmbeddingRegistry` funcionen limpiamente y los
   submódulos puedan usar imports relativos entre sí (`from .base import Embedding`).
   Sin `__init__.py` explícito, Python 3 lo trataría como namespace package (también
   funciona), pero ser explícito es más claro.
2. **Define la API pública del paquete**: los consumidores escriben
   `from embeddings import EmbeddingRegistry, EmbeddingService` en vez de meterse en
   submódulos. Si luego se renombran o reorganizan los internos, solo cambia este archivo.

Importante: **importar estos módulos NO carga ningún modelo**. Todos los constructores
(`lms.embedding_model(...)`, `AutoModelForMaskedLM.from_pretrained(...)`) ejecutan en
tiempo de *instanciación*, y esa solo ocurre dentro de `EmbeddingRegistry.get()` la
primera vez que se pide. La garantía de carga perezosa viene del registry, no de este archivo.

## Tabla de cambios (viejo → nuevo)

| Actual | Nuevo | Patrón / motivo |
|---|---|---|
| `EmbeddingModel` (holder con getters `get*Model()`) | Una clase por modelo en `embeddings/`: `DenseEmbedding`, `SpladeSparseEmbedding`, `ColbertMultivectorEmbedding` | **Strategy** — cada embedding es autocontenido: carga, dispositivo y post-procesamiento propios |
| Carga eager de los 4 modelos en `TextProcessor.__init__` | `EmbeddingRegistry.get(name)` carga la primera vez que se pide y cachea la instancia | **Lazy Factory / Registry** — nada se carga hasta que hace falta; búsqueda solo carga dense + sparse |
| Pooling SPLADE dentro de `TextProcessor.generate_sparse_vector()` | Dentro de `SpladeSparseEmbedding.embed_batch()` | Encapsulamiento — la lógica del modelo vive con el modelo |
| `768` hardcodeado en `QdrantController.vectors_config` | `PipelineConfig.dense_dim` / `multivector_dim`, leídos por ambos lados | Single source of truth (dataclass de config) |
| Nombres de modelos como strings dentro de `EmbeddingModel.__init__` | Campos de `PipelineConfig` (`dense_model_name`, `sparse_model_repo`, ...) | Single source of truth — cambiar modelo = tocar la config, no el código |
| Chunking + embeddings en una sola clase (`TextProcessor`) | `MarkdownChunker` (solo texto) + `EmbeddingService` (solo modelos) | **SRP** — separación de responsabilidades |
| Tres métodos `generate_*` llamados en secuencia desde `main.py` | Una llamada a `embed_texts(texts)`; añadir un embedding nuevo = registrarlo en el registry | **Facade** sobre el registry — el pipeline no necesita saber qué embeddings existen |
| Global `db`, `tp` pasado de función en función, dataclass `Chunk` dentro de `main.py` | Objeto `Pipeline` (`.ingest()` / `.search()`) + `VectorPoint` en `db/` | **Composition root / DI** — desaparecen los globals y la dataclass redundante (`@dataclass` + `__init__` manual) |
| Sparse calculado texto a texto, sin loteo | `embed_batch(texts)` por tipo de embedding (LM Studio acepta listas) | Batching — subidas mucho más rápidas |

## Bugs que se arreglan de paso

1. **La GPU nunca se usaba para el sparse**: `TextProcessor.__init__` calcula
   `device = "cuda" if torch.cuda.is_available() else "cpu"` pero nunca lo usa;
   el modelo SPLADE jamás recibe `.to(device)`. Solución: cada embedding gestiona
   su propio dispositivo (`SpladeSparseEmbedding.__init__`).
2. **`upload_documents()` referencia un global `db`** que solo existe porque
   `__main__` lo define. Desaparece con el objeto `Pipeline`.
3. **Dataclass `Chunk` redundante**: declaración `@dataclass` y `__init__` manual
   con nombres de argumentos distintos; además es un concepto de la capa DB que
   vivía en `main.py`. Lo sustituye `VectorPoint(id, payload, vectors)`.

## Notas al aplicar

- La forma de ejecutar no cambia: `PYTHONPATH=src python -c "import main; main.__main__()"`
  (los subpaquetes nuevos son paquetes normales; las imports por nombre siguen funcionando).
- `CorrectionAgent.py` queda sin tocar (es independiente); si se quiere, puede aplicar
  el mismo patrón de carga perezosa a su `llm_model` de nivel de módulo.
- El ABC `VectorDBInterface` se mantiene tal cual — ya estaba bien.
- Orden sugerido: `config.py` → `embeddings/` (base + clases) → `registry` + `service`
  → `chunking/` → `db/` → `pipeline.py` → `main.py`.

        self.embedding_model = lms.embedding_model("text-embedding-embeddinggemma-300m-qat")
        self.multivector_model = lms.embedding_model("text-embedding-colbertv2.0") 
        self.tokenizer_model = tokenizer = AutoTokenizer.from_pretrained("naver/splade-v3-distilbert")
        self.sparse_model = AutoModelForMaskedLM.from_pretrained("naver/splade-v3-distilbert")

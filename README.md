- Procesar .md y pdfs por separado y ignorar código.
- Diferentes formas de dividir los documentos por chunks, probar:
	1. Paragrafos
	2. Semantica
	3. Ventana Deslizante
- Necesito:
	1. Modelo de Embedding -> Qwen3 4B Embedding contextwindow
	2. Tokenizador 
	3. Herramienta de Chunking
	4. Base de datos -> Qdrant
    5. Modelo de Reranking -> Gemma4
    6. LLM -> Gemma4 E4B 131k contextwindow


Total: 12GB de VRAM

Para el chunking semantico, el modelo de embedding del notebook se queda corto con solo una ventana de contexto de 256 tokens, o se mira de cambiar el breakpoint threshold o utilizar otro modelo de embedding.

> Utilizar gemmaembedding: Dimensiones 768 y Máx Token 2048.

El mejor método para dividir mis apuntes en chunks es el semántico

Mirar que configuracion de HNSW funciona mejor para mi caso

Probar SPLADE con mis apuntes

Probar Multivectores para mis documentos (Dense Retrieval + ColBERT rerank)

ColPali o similares para PDFs

Chunks de 500 a 1000 palabras.

- Base de datos para guardar el historial de conversaciones.
- Agente de corrección de fallos ortograficos.
- Agente o algoritmo para enriquezer los tags u otros metadatos.

# Probar
- Probar chunking jerarquico por encabezados (markdown): MarkdownNodePardser o HierarchicalNodeParser de LLamaIndex
- Mirar si JEV podría ser útil
- Embeddinggemma + Gemma4-12B
- Qwen3Embedding + Gemma4-12B
- Qwen3Embedding + Qwen3Rerank + Gemma4-E4B

contextwindow:
- embedding:8k
- rerank: 1k
- llm: 65k

- Mirar como unificar la obtencion de llms y embeddings
- Probar si el sistema mejora pasandolo todo a lowercase + stemming o lemmatization + enrichment
- Aplicar un paso de normalizacion de texto que corrija errores ortograficos usando LLMs.
- Canviar los headers en los que se dividen los chunks.
- Mirar el mejor método de quantización.
- Unificar fuente de llm's y embbeddings
# Definir dataset de pruebas

"""Vector index. Start with numpy cosine similarity, saved to data/index/.

Write it by hand first so you understand it, then compare with a real vector DB
(Chroma, pgvector, LanceDB) and be able to explain the trade-offs: ANN vs exact
search, metadata filtering, updates and re-indexing.

TODO(milestone 3): build(chunks, embed_fn), save(), load(), search(query_vec, k)
"""

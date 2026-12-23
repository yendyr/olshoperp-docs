# Local KB vector store risk guards (KB-LV1…KB-LV13)

**OlshopERP product default:** `AI_KB_VECTOR_DRIVER=local` (MariaDB JSON embeddings + PHP cosine). Store id: `local:kb-corpus`.

**Hard-deprecated:** Gemini File Search Store (`AI_KB_VECTOR_DRIVER=gemini`). Answer generation still uses Gemini chat. Embeddings use **`gemini-embedding-001`** (not retired `text-embedding-004`).

PHPUnit sets `AI_KB_VECTOR_DRIVER=local`.

Canonical: **`Modules/AI/docs/kb-assistant.md`**. Catalog: `Modules\AI\Support\KbLocalVectorRiskTestCatalog`.

| ID | Surface | Needle |
|----|---------|--------|
| **KB-LV1** | Store id normalize | `[KB-LV1] local store ids are never prefixed with fileSearchStores` |
| **KB-LV2** | Indexer resolve | `[KB-LV2] local vector driver resolves store without creating a Gemini store` |
| **KB-LV3** | Upsert skip | `[KB-LV3] local upsert skips unchanged chunk hash model and dimensions` |
| **KB-LV4** | Upsert replace | `[KB-LV4] local upsert replaces chunk when content hash changes` |
| **KB-LV5** | Soft delete | `[KB-LV5] soft-deleted local chunks are excluded from retrieval` |
| **KB-LV6** | Cosine rank | `[KB-LV6] local retrieval ranks higher cosine similarity first` |
| **KB-LV7** | Min similarity | `[KB-LV7] local retrieval drops chunks below min similarity` |
| **KB-LV8** | Empty store | `[KB-LV8] local retrieval returns empty list for empty store` |
| **KB-LV9** | Leftover Gemini id | `[KB-LV9] local vector driver ignores leftover Gemini store id` |
| **KB-LV10** | Monitor | `[KB-LV10] local monitor snapshot never calls Gemini document list` |
| **KB-LV11** | Model / dims | `[KB-LV11] local upsert re-embeds when embedding model or dimensions change` |
| **KB-LV12** | Retriever route | `[KB-LV12] KbVectorRetriever uses local path for empty store` |
| **KB-LV13** | Embedding model id | `[KB-LV13] default local embedding model is gemini-embedding-001 not text-embedding-004` |

Optional MariaDB dump (not shipped by default): `Modules/AI/database/seeders/sql/ai_kb_corpus_chunks.sql.gz` via `php artisan ai:seed-kb-corpus-chunks` / `KbCorpusChunkCatalogSeeder` (skipped when gzip absent).

```bash
php artisan test --compact \
  Modules/AI/tests/Feature/KbLocalVectorRiskGuardTest.php \
  Modules/AI/tests/Unit/KbLocalVectorStoreTest.php \
  Modules/AI/tests/Architecture/DomainKbLocalVectorRiskGuardTest.php
```

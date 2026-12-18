# CyberRAG: A RAG-Based Cybersecurity Knowledge Assistant

**Project plan and system design**

| Item | Detail |
|---|---|
| Course | CSE488 – Big Data Analytics, East West University, Fall 2026 |
| Instructor | Dr. Mohammad Rezwanul Huq |
| Team | Abu Zafar Mohammad Billah Miskat (2022-2-60-027), Alisha Khan Ushna (2023-1-60-211), Nafis Ahmed Ronim (2022-2-60-097), Aniruddho Manab Deb (2022-3-60-153) |
| Reference paper | Alhuzali, A. (2025). *LLM-powered threat intelligence: a retrieval-augmented generation approach for cyber attack investigation* (RAGIntel). PeerJ Computer Science 11:e3371. DOI 10.7717/peerj-cs.3371. https://peerj.com/articles/cs-3371/ |
| Document status | Planning document, version 1.6 (2026-12-17). Version 1.6 brings the plan in line with the finished build notebook (`notebooks/01_build_pipeline.ipynb`): measured counts, sizes and timings replace the estimates. Version 1.5 dropped the LLM-generated synthetic questions: index recall is measured on the labelled evaluation questions (§12.3), and the 20 OWASP evaluation questions are written by the team (§17.1). Version 1.4 removes the NVD / CVE dataset and makes the plan simpler: the corpus is now three sources. The changes are listed in §0. Version 1.3 is kept as `docs/PROJECT_PLAN_v1.3.md`. |
| Project folder | `D:\cyber_rag_cse488` |

---

## 0. What changed in versions 1.4–1.6

**Versions 1.5 and 1.6 (after the build notebook was written):**

| What | Now | Where |
|---|---|---|
| Synthetic questions | **None.** Index recall vs Flat is measured on the 60 labelled questions; index speed is timed with 1,000 stored child vectors kept in memory only | §12.3 |
| OWASP questions | The 20 OWASP questions are written by the team; no AI-generated questions are added | §17.1 |
| Local LLM | **LM Studio** (`google/gemma-4-e4b`; alternative `qwen3.5-4b` with thinking off) replaces Ollama; Gemini is the Colab default | §15 |
| NIST corpus | The Spanish translation of SP 800-207 is excluded (253 of 254 PDFs parsed, 251 after deduplication) | §7 |
| ChromaDB | Storage only; FAISS does every search | §11 |
| Sizes and timings | Measured values from the notebook replace the estimates | §9.6, §12 |

**Version 1.4:**

Version 1.4 removes one dataset and everything that existed only because of it. Nothing else in the design changes.

| What | Before (v1.3) | Now (v1.4) | Why |
|---|---|---|---|
| Sources | Four: NIST, OWASP, MITRE ATT&CK, NVD (221,070 CVE records) | **Three: NIST, OWASP, MITRE ATT&CK** | The NVD data caused most of the special cases in the plan. Three sources are enough for the course |
| Corpus size | About 300,000 child chunks, 76% of them CVE cards | **About 75,000 child chunks** (§9.6) | Still far above the guide's minimum of 5,000 |
| CVE-specific parts | CVE cards, CVE child/parent rule, duplicate-group collapse, CVE-ID lookup with a "not in the knowledge base" message, severity / year / KEV filters | **All removed** | They only served the NVD data |
| Per-source candidates (source quota) | Reserved places for NIST, OWASP and MITRE, with a `use_source_quota` switch | **Removed.** The per-source share of the top results is measured in the evaluation; a quota is added only if one source is clearly starved | The quota protected the three small sources from CVE cards. NIST is now the largest source (about 87%), so its effect is measured first (§17.2) and a quota is added only if needed |
| FAISS study parameters | Set for about 300,000 vectors | **Set again for about 75,000 vectors** (§12.2); same index families | Cluster counts and training sizes depend on corpus size |
| Filters | Source, severity, year, KEV | **Source, document, ATT&CK object type and tactic** (§13.1) | Only filters the metadata really supports |
| Semantic-cache identifier rule | CVE, CWE, ATT&CK IDs and SP numbers | **ATT&CK IDs, NIST control IDs, SP numbers and any other token that contains a digit** (§13.3) | No CVE records in the corpus |
| Labelled questions | 40 (10 per source) | **60 (20 per source)** (§17.1) | Guide needs at least 30; more questions give steadier scores. The 20 OWASP questions are written by the team (v1.5, §17.1) |
| RAG vs LLM-only | 20 questions, 5 per source | 20 questions, split 7 / 7 / 6 over the three sources (§17.4) | Same total, three sources |
| Week-1 thin slice | OWASP + MITRE + 5,000 CVEs | **OWASP + MITRE end to end, then NIST** (§20.2) | The two small sources prove the design fastest |
| Numbering | §8.3 NVD fields, §9.4 NVD cards; 14 pipeline steps | Both removed, so old §8.4 is now §8.3 and old §9.5–§9.7 are now §9.4–§9.6; 12 pipeline steps | Empty sections removed |

---

## Contents

0. [What changed in versions 1.4–1.6](#0-what-changed-in-versions-1416)
1. [Summary](#1-summary)
2. [Problem statement](#2-problem-statement)
3. [Reference paper: what we adopt and what we change](#3-reference-paper-what-we-adopt-and-what-we-change)
4. [How the plan meets the course requirements](#4-how-the-plan-meets-the-course-requirements)
5. [System architecture](#5-system-architecture)
6. [Environment, portability and notebook rules](#6-environment-portability-and-notebook-rules)
7. [Datasets](#7-datasets)
8. [Text processing: parsing, cleaning, deduplication](#8-text-processing-parsing-cleaning-deduplication)
9. [Chunking: the parent–child design](#9-chunking-the-parentchild-design)
10. [Embeddings](#10-embeddings)
11. [Storage: Parquet, NumPy and ChromaDB](#11-storage-parquet-numpy-and-chromadb)
12. [FAISS indexing and comparison](#12-faiss-indexing-and-comparison)
13. [RAG backend (FastAPI + LangChain)](#13-rag-backend-fastapi--langchain)
14. [Prompt template](#14-prompt-template)
15. [LLM options](#15-llm-options)
16. [Web frontend (React)](#16-web-frontend-react)
17. [Evaluation plan](#17-evaluation-plan)
18. [Bonus items](#18-bonus-items)
19. [Project folder structure](#19-project-folder-structure)
20. [Timeline, build order and cut line](#20-timeline-build-order-and-cut-line)
21. [Risks and mitigations](#21-risks-and-mitigations)
22. [Open decisions](#22-open-decisions)
23. [Final report checklist](#23-final-report-checklist)
24. [References](#24-references)
25. [Appendix A. OWASP test questions](#appendix-a-owasp-test-questions-first-set)

---

## 1. Summary

We are building a web-based question-answering assistant for cybersecurity. Its answers come from three public knowledge sources:

| Source | What it contributes |
|---|---|
| **NIST** | Security standards and controls |
| **OWASP Cheat Sheets** | Secure development practice |
| **MITRE ATT&CK** | Attacker tactics, techniques, groups and software |

**How it works:**
- **Text processing:** text is cleaned and deduplicated, then split into **parent–child chunks**.
- **Embeddings:** chunks are embedded with **two sentence-embedding models**, which we compare: `bge-small-en-v1.5` and `all-MiniLM-L12-v2`.
- **Storage:** vectors live in **FAISS** indexes (Flat as the exact baseline; IVF-Flat, IVF+PQ and HNSW compared), which do all vector retrieval when answering (BM25 adds keyword candidates). One **ChromaDB** collection is the persistent vector database: it stores every child's vector, text and metadata. It does no searching; for a filtered search, the matching IDs come from the metadata (ChromaDB `get(where=…)` in the notebook, the same columns of the children Parquet in the backend) and FAISS Flat searches only those.
- **Answering:** a **FastAPI + LangChain** backend retrieves candidates with FAISS and BM25, re-ranks them with a cross-encoder, and asks an LLM to answer *only* from those passages, citing them.
- **Interface:** a **React** chat interface shows the answer, the cited sources and their scores, plus the retrieval settings.

**Build and demo machines:**
- Everything heavy (embedding, index building) runs once on a Windows PC with an NVIDIA RTX 4060 Ti.
- The finished system runs unchanged on an Apple Silicon MacBook for the live demo.

**Corpus size (measured):** 75,656 child chunks in the default set (bge-small, setting A) from 25,620 parents; setting B has 38,836 and MiniLM-A 78,714 (§9.6). That is well above the course minimum of 5,000 and the recommended 10,000.

---

## 2. Problem statement

Cybersecurity knowledge is scattered across sources that differ in format and purpose:
- long standards documents (NIST PDFs)
- practical guides (OWASP Markdown)
- a structured threat knowledge graph (MITRE ATT&CK STIX JSON)

**Why this is hard for analysts and students:**
- **Manual search is slow.** They must search each source separately and connect the results by hand.
- **Standalone LLMs are unreliable here.** They hallucinate, their knowledge is out of date, and they cannot cite where an answer comes from.

**Goal:** a single assistant that:
1. accepts a natural-language cybersecurity question;
2. retrieves the most relevant passages from all three sources;
3. generates an answer grounded only in those passages, with numbered citations;
4. says clearly when the sources do not contain enough information;
5. shows the user the evidence (sources, metadata, similarity scores) and lets them change retrieval settings.

---

## 3. Reference paper: what we adopt and what we change

**Status of the facts below.** The citation, the benchmark sizes and the pipeline settings were checked against Crossref, the CTIBench dataset page and the author's public code (`github.com/AbeerAlhuthali/RAGIntel`, Apache-2.0). The paper's own site blocks automated access, so **every result figure marked (verify) must be read from the paper PDF by a team member before it is used in the summary or the report.**

**RAGIntel in brief:**
- **Knowledge base:** MITRE ATT&CK pages only, saved as HTML.
- **Chunking:** hierarchical parent–child, with 2,000-character parents (200 overlap) and 500-character children (50 overlap).
- **Embeddings:** `nomic-embed-text-v1.5`.
- **Retrieval:** hybrid FAISS + BM25. The author's code takes the top 10 from each, merges and deduplicates them, and re-ranks with FlashRank inside a `ContextualCompressionRetriever`. The number of passages finally sent to the LLM is (verify).
- **Generation:** zero-shot prompts to GPT-4o mini, GPT-3.5 Turbo, BART-base and Flan-T5-small. The author's code uses temperature 0.1 (verify against the paper).
- **Evaluation:** 339 queries, scored with RAGAS metrics:
  - CTI-ATE (60 items) and CTI-TAA (50 items) from **CTIBench**;
  - CTI-ATTACK (229 attack descriptions), which is **not** a CTIBench task. Its origin is (verify).

**Their findings:**
- The abstract reports that RAGIntel performs **comparably to standalone LLMs**. It does not claim that retrieval clearly helped.
- Retrieval quality depended heavily on the dataset: context precision on attribution queries (CTI-TAA) was about 0.091 (verify).
- Answers were relevant (about 0.8, verify), but factual correctness stayed low: about 0.150 on CTI-ATE, 0.037 on CTI-TAA and 0.115 on CTI-ATTACK (verify).

| Aspect | RAGIntel | Our project | Adopted / changed |
|---|---|---|---|
| Sources | MITRE ATT&CK only | NIST + OWASP + MITRE ATT&CK (STIX) | **Changed:** broader coverage |
| Corpus | MITRE HTML pages | About 75,000 child chunks with metadata | **Changed:** much larger |
| Chunking | Parent–child by character count | Parent–child by **document structure** (sections and cards), children measured in tokens | **Adopted** the idea, **changed** how parents are defined |
| Embeddings | nomic-embed-text-v1.5 | bge-small-en-v1.5 **vs** all-MiniLM-L12-v2 (compared) | **Changed** |
| Vector store | FAISS | FAISS (IVF-Flat / IVF+PQ / HNSW compared against Flat) + one ChromaDB collection | **Extended** with an index study |
| Hybrid retrieval | FAISS + BM25 | FAISS + BM25 + metadata filter | **Adopted and extended** |
| Re-ranking | FlashRank | Cross-encoder (sentence-transformers) | **Changed** |
| Interface | Research pipeline | FastAPI + React chat app showing the evidence | **Added** |
| Evaluation | RAGAS on 339 queries | P@k, R@k, MRR on 60 labelled queries; RAG vs LLM-only (1–5 rubric) on 20; index, model, chunking, hybrid and re-ranking experiments | **Changed** to the course protocol |
| Attribution | Weak context precision on CTI-TAA | MITRE **procedure lines** on actor cards (§9.3) | **Design choice**, tested on CTI-TAA items (§17.7). We do not claim an improvement until measured. |

---

## 4. How the plan meets the course requirements

| Guide section | Requirement | Where it is covered |
|---|---|---|
| 3.1 | Real-world problem, reference paper (cited properly), one-page summary, presentation | §2, §3 (presentation already given); citation in the header and §24. The one-page summary goes in `docs/ragintel_summary.md` (**TODO**, written from the paper PDF) |
| 3.2 | Text dataset, at least 5,000 chunks (10,000+ encouraged), metadata, license and terms, no personal data | §7, §9.6 (about 75,000 chunks; licenses in §7.2) |
| 3.3 | Cleaning, exact and near-duplicate removal, chunking with a justified size and overlap (2 settings encouraged), justified embedding model, persistent storage | §8, §9, §10, §11 |
| 3.4 | FAISS index, deliberate metric, at least 2 index types compared on recall@k, latency, size and build time; parameter tuning; justified final choice | §12 (three approximate families against the exact baseline) |
| 3.5 | FastAPI/Flask service: query → embed → retrieve → (filter/re-rank) → prompt → LLM; answer only from context; cited chunks with scores; full prompt template in the report | §13, §14 |
| 3.6 | Chat interface; answer with sources and scores; user can change k / index type | §16 |
| 3.7 | 30+ labelled queries; P@k, R@k, MRR; RAG vs LLM-only on 20+ queries (1–5 rubric for correctness, groundedness, relevance); comparison with the paper | §17 |
| 4 | Bonus: hybrid search, cross-encoder gain, 2 embedding models, Spark, semantic cache | §18 (all five planned, built after the core, §20.2) |
| 5 | Milestones M1–M5 and final report contents | §20, §23 |
| Integrity | Cite all external code, data and models; include **all generative-AI prompts in full** | §23 |

**Grade weighting:** M1–M4 are 15% each; **M5 (web app + demo + report) is 40%.** That is why the frontend is React (the option the guide prefers) and why the report has its own scheduled time.

---

## 5. System architecture

The system has three layers: build, answer, and evaluate.

```mermaid
flowchart TB
  subgraph BUILD["1 · Build (Jupyter notebook, PC + RTX 4060 Ti, run once)"]
    S[Sources<br/>NIST · OWASP · MITRE] --> P[Parse]
    P --> C[Clean + document-level dedup]
    C --> K[Parent–child chunking<br/>settings A and B]
    K --> D[Chunk-level dedup<br/>hash · MinHash LSH / Spark]
    D --> E[Embed<br/>bge-small-en-v1.5 · all-MiniLM-L12-v2]
    E --> ST[(Parquet + NumPy)]
    ST --> CH[(ChromaDB<br/>one collection)]
    ST --> FI[(FAISS<br/>Flat · IVF-Flat · IVF+PQ · HNSW)]
    D --> BM[(BM25 index · bm25s)]
  end
  subgraph SERVE["2 · Answer (FastAPI + LangChain backend, React frontend; PC or Mac)"]
    UI[React chat UI] --> API[POST /ask]
    API --> QE[Embed query]
    QE --> SC{Semantic cache hit?}
    SC -- yes --> OUT
    SC -- no --> HR[Retrieve<br/>chosen FAISS index + BM25]
    HR --> PM[Children → parents]
    PM --> RR[Cross-encoder re-rank]
    RR --> CP[Build prompt within the context budget]
    CP --> LLM[LLM]
    LLM --> OUT[Answer + cited chunks + scores + timings<br/>shown in the React UI]
  end
  subgraph EVAL["3 · Evaluate (notebook)"]
    R1[Retrieval: P@k · R@k · MRR]
    R2[RAG vs LLM-only: 1–5 rubric]
    R3[Index · model · chunk · hybrid · re-rank · cache experiments]
  end
  FI --> HR
  BM --> HR
  CH -. browsing · filtered search in the notebook .-> EVAL
```

**FAISS is the only vector search on the answer path,** as guide §3.5 requires (query → embed → FAISS retrieve).
- **Unfiltered search** uses the index type chosen in the UI. BM25 and the re-ranker hide most index differences in the final answer, so the trade-offs from §12 are shown in the Diagnostics panel: the chosen index's own search time and its overlap with the exact top 40 (§16).
- **Filtered search** (source, document, ATT&CK object type or tactic) always uses the exact Flat index with an ID selector. Approximate indexes can lose much of their recall under selective filters (measured in §12.3). Exact search under a filter is always correct and scores only the selected rows, and even over the whole corpus it takes only a few milliseconds (§12.4).
- **ChromaDB** stores the default set's children (bge-small, setting A) with their vectors, text and metadata. It is **storage only: FAISS does every search.** For a filtered search in the notebook, ChromaDB returns the IDs that match the metadata (`collection.get(where=…)`), and FAISS Flat searches only those IDs. The backend does not load ChromaDB: it builds the same ID list from the children Parquet columns (§13.1, step 4).

**Key principle: build once, use everywhere.**
- **What is built once:** every expensive step (parsing, chunking, embedding, index training) runs once on the PC.
- **What gets saved:** results go to ordinary files (Parquet, NumPy, `.faiss`, the ChromaDB folder) that work on Windows, macOS and Colab.
- **What the backend does:** it only loads those files and embeds the user's question.

---

## 6. Environment, portability and notebook rules

### 6.1 Machines

| Role | Machine | Used for |
|---|---|---|
| Build | Windows 11 PC, RTX 4060 Ti 16 GB, 31 GB RAM, Python 3.11 venv in `D:\cyber_rag_cse488\.venv` | Embedding (GPU), index building, evaluation |
| Demo | Apple Silicon MacBook | Running FastAPI + React live: query embedding on MPS or CPU, FAISS on CPU |
| Sharing | Google Colab | Sharing the notebook with others; it uses `MyDrive/cyber_rag_cse488` |

### 6.2 Portability rules

1. **Hardware detection:** use CUDA, then Apple MPS, then the CPU, chosen automatically.
2. **FAISS on the CPU (`faiss-cpu`):**
   - The FAISS GPU builds only exist for Linux.
   - Indexes built on the CPU are files that open the same way on the Mac.
   - The heavy work (embedding) still uses the GPU, through sentence-transformers.
3. **No CUDA-only libraries in the backend.** `faiss-gpu`, `bitsandbytes` and `flash-attn` are not used.
4. **The same Python version and pinned library versions on both machines.**
   - A shared `requirements.txt` holds the common pins.
   - PyTorch is installed per platform, at the **same version** on both: `requirements-cuda.txt` uses the PyTorch CUDA wheel index on Windows; the Mac uses the plain wheel. Pinned: `torch==2.14.1+cu130` on the PC (cu130 index), `torch==2.14.1` on the Mac (MPS built in).
   - **`faiss-cpu` pin:** versions 1.16.0 and later ship an Apple Silicon wheel only for **macOS 15 or newer**; 1.13.0 to 1.15.1 support macOS 14. **Pinned: `faiss-cpu==1.16.1`** (`requirements.txt`), so the demo Mac needs macOS 15 or newer. If it runs macOS 14, re-pin both machines to 1.15.1 and rebuild the index files.
   - **Mac check (first week of coding, §20):** loading the pip `torch` and `faiss-cpu` wheels in one process can load two copies of the OpenMP library ("OMP: Error #15", hangs or crashes). Test `import torch`, then `import faiss`, then one search inside a FastAPI worker. The notebook always calls `faiss.omp_set_num_threads(1)` on macOS (also better for single-query latency), and the backend does the same. If the test still fails, set `KMP_DUPLICATE_LIB_OK=TRUE` only as a stopgap, or install faiss from conda-forge.
5. **The corpus is embedded once.** On the Mac, only questions are embedded, in full fp32 precision.
6. **Paths are relative to the project folder,** found automatically. There are no hard-coded `D:\` paths, so the folder can be copied anywhere.
7. **Portability check:** run the 60 test questions on both machines and confirm the top-k parent IDs match (§17.6).

### 6.3 Notebook rules (from the project brief)

| Rule | Implementation |
|---|---|
| One project folder | Everything lives under `D:\cyber_rag_cse488` (or the Colab or Mac equivalent) |
| No repeated downloads | Before any download (packages, models, data), check whether it already exists. Packages are checked with an import test. Models are cached in `models/` through `HF_HOME`. |
| Save outputs | Every step writes its result (Parquet, NumPy, `.faiss`, ChromaDB folder, JSON results) and later runs load it |
| Safe to re-run | Every step: `if output exists and not FORCE: print("✓ <step> already done — loading <path>")`, otherwise run and save. Each step has its own `FORCE_*` switch. |
| Memory management | An IPython `post_run_cell` hook runs `gc.collect()` and clears the GPU cache after every cell; heavy steps delete their large objects when done |
| Configurable LLM | One cell selects the LLM provider and model; the rest of the notebook and the backend call one shared function |

### 6.4 Software stack

| Area | Packages |
|---|---|
| Orchestration | `langchain` 1.x, `langchain-community` 0.4.2 (pinned: the package was archived in June 2026 but still works), `langchain-huggingface` |
| Embeddings / ML | `sentence-transformers`, `torch` (CUDA build on the PC, MPS on the Mac), `transformers` |
| Vectors | `faiss-cpu`, `chromadb` |
| Text | `pymupdf` (PDF), `bm25s` (fast BM25 with save/load), `datasketch` (MinHash LSH), `pyspark` (bonus), `pandas`, `pyarrow` |
| LLM clients | Installed per provider by the LLM cell: `langchain-openai` (LM Studio locally, the default, and OpenRouter, both OpenAI-compatible), `langchain-google-genai` (Gemini, the Colab default), `langchain-groq` (§15) |
| Backend | `fastapi`, `uvicorn`, `pydantic` |
| Frontend | React (Vite), plain `fetch` to the backend |
| Evaluation | `numpy`, `pandas`, `matplotlib` |

`langchain` 1.x requires Python 3.11 or newer; the project venv is Python 3.11.9.

---

## 7. Datasets

### 7.1 Sources in `D:\cyber_rag_cse488\dataset`

| Source | Folder | Format | Contents (measured) | Used | Not used |
|---|---|---|---|---|---|
| **NIST publications** | `datasets--ethanolivertroy--nist-publications-raw/snapshots/…/` | PDF + `metadata.json` | 254 PDFs (789 MB); series include SP 800 (88) and SP 1800 (14), plus IR, CSWP, FIPS and SP 500. 5.87 million words over 19,931 pages in the 253 parsed PDFs (measured) | All readable English PDFs: 253 parsed, 251 kept after deduplication | The Spanish translation of SP 800-207 (`Zero Trust Architecture.pdf`, not English); 1 byte-identical duplicate (SP 800-53r5 stored twice); 1 scanned PDF with no text layer (IR 7085) |
| **OWASP Cheat Sheet Series** | `CheatSheetSeries/cheatsheets/` | Markdown | 144 cheat sheets; 353,287 words; 3,439 heading-delimited sections | `cheatsheets/*.md` (140 kept: 4 near-empty redirect stubs are removed) | `cheatsheets_draft/`, index pages, `assets/` images |
| **MITRE ATT&CK (STIX 2.1)** | `data/attack-stix-data/` | JSON | Version 20.1. Active objects: Enterprise 26,253, Mobile 2,627, ICS 2,516. **2,436 unique knowledge objects**: 935 techniques (552 sub-techniques), 182 groups, 972 software, 109 mitigations, 61 campaigns, 39 tactics, 120 data components, 18 assets. 19,482 procedure ("uses") lines | `enterprise-attack.json`, `mobile-attack.json`, `ics-attack.json` (latest only) | The 118 numbered older-version files |

**Language:** the corpus is English. The NIST folder also holds a Spanish translation of SP 800-207; the parser drops any PDF whose share of common English words is below 0.08, which removes it (`outputs/nist_excluded.json`).

**Unused folder:** the `dataset\nvd` folder left on disk is not used and is not read by any parser.

**NIST collection note (guide §3.2 asks for the collection method).** The Hugging Face dataset card says 596 PDFs, but the repository itself (commit `85815d5`) contains exactly 254, and all 254 are on disk. We use the complete published repository. The report states this.

**NIST metadata.** `metadata.json` has only a title, a detail URL and a local path. The parser takes the series and number from the detail URL (for example `…/pubs/sp/800/88/r2/final`), and the date from the PDF's own metadata or cover page. Two PDFs (SP 800-53r5 and SP 800-207) are not listed in `metadata.json` and get their fields from the file name.

### 7.2 Licenses and terms of use

| Source | License / terms | Notes for the report |
|---|---|---|
| NIST | Works of the US government: public domain in the US. The Hugging Face mirror is marked CC0-1.0. | Cite the dataset and the NIST CSRC |
| OWASP Cheat Sheets | Creative Commons Attribution-ShareAlike 4.0 | Attribute OWASP |
| MITRE ATT&CK | ATT&CK Terms of Use (free to use with attribution and copyright notice) | Include the MITRE copyright notice from the dataset's `LICENSE.txt`; show it in the UI footer |

**Personal data.** The sources contain no sensitive personal data. They do contain incidental public credits: NIST front matter lists author names and contact e-mails. The cleaning step masks e-mail addresses and reports how many were masked (§8.2).

### 7.3 Metadata kept for each record

`source`, `doc_id`, `title`, `category` (e.g. SP 800, cheat sheet, technique, group), `section_path`, `date` (publication or modification date, where available), `url` (or the identifier needed to build one). Source-specific fields are added on top:
- **NIST:** series and publication number
- **OWASP:** file name
- **MITRE:** ATT&CK ID, object type, domains (a list, because 100 objects appear in more than one domain file), tactics, platforms

---

## 8. Text processing: parsing, cleaning, deduplication

### 8.1 Parsing (one parser per source → one common document format)

| Source | Parser | Output: one document = |
|---|---|---|
| NIST | PyMuPDF page text. Sections come from the **bookmark tree** (`get_toc`) when it is usable, otherwise from **numbered headings** (at least 3 in a row), otherwise the whole document is one section split only by the size cap. Measured: 187 / 53 / 13 PDFs | One publication, with its section tree |
| OWASP | Plain file read; headings detected by Markdown `#` levels (outside code fences) | One cheat sheet, with its heading tree |
| MITRE | `json` STIX loader; objects de-duplicated by STIX ID across the three domain files; relationship objects linked to their source and target objects | One object card (§9.3) |

Everything is saved to `data/processed/documents.parquet`.

### 8.2 Cleaning and normalization

| Source | Cleaning steps |
|---|---|
| All | Unicode NFKC normalization; fix broken encodings; collapse whitespace; join words broken across lines by hyphens; mask e-mail addresses |
| NIST | Remove page headers and footers (lines repeated on more than 30% of pages); remove page numbers, the table of contents, reference and bibliography sections, and blank pages; keep `[Assignment: …]` placeholders |
| OWASP | Turn `[text](url)` into `text`; drop image references and HTML comments; keep code blocks and tables intact |
| MITRE | Remove `(Citation: …)` markers; turn `[name](https://attack.mitre.org/…)` into `name`; remove `<code>` tags but keep their content |

### 8.3 Deduplication (required by the guide, §3.3)

**Order:** document-level deduplication → chunking → chunk-level deduplication on children.

0. **Empty or stub documents:** documents with fewer than 20 words after cleaning (a scanned PDF with no text layer, OWASP redirect stubs) are removed.
1. **Whole-document exact duplicates:** a SHA-256 hash of the file, and a second hash of the normalized cleaned text. The text hash catches the same publication saved as two different files. Measured: 2,833 → 2,827 documents (5 empty or stub, 1 same file, 0 same text).
2. **Chunk-level exact duplicates:** a SHA-256 hash of the normalized chunk **body, without its context header**. Hashing the header too would make identical boilerplate in two documents look different.
3. **Near duplicates:** MinHash (128 permutations, word 5-gram shingles) + LSH with Jaccard similarity ≥ 0.9, again on the body only. This catches NIST boilerplate (disclaimers, "available free of charge" notices).
   - **First build:** `datasketch` for all three sources.
   - **Bonus version:** Spark for the same chunks (§18). One `DEDUP_ENGINE` switch (`datasketch` / `spark`) selects which output the build uses.

**What is removed:** exact and near-duplicate children in NIST and OWASP prose, and in MITRE only when both children belong to the same card. A MITRE card never loses its only child to another object's card; such pairs are counted and reported, not removed. Duplicate children are removed from the children file **before embedding**, so they never get a vector; the count is recorded and the parent's text is left intact. In each set, 91 parents lose all their children this way, so search cannot reach them.

**Report output:** `outputs/dedup_report.csv` (documents per stage and source) and `outputs/dedup_report_chunks.csv` (children per set and source: before, exact, near, after, MITRE cross-card pairs kept). Setting A removes 699 NIST and 5 OWASP children and no MITRE children.

---

## 9. Chunking: the parent–child design

### 9.1 Concept

- **Parent:** a meaningful unit of text: one *section* of a document, or one *card* for a record. This is what the **LLM reads**.
- **Child:** a small piece cut *inside* one parent. This is what **FAISS searches**.
- **Link:** every child stores the `parent_id` of its parent.

**Only children are embedded.** Parents are stored as plain text in `parents.parquet` and fetched by ID when needed.

**Why two sizes:**
- A small child has one precise topic, so its vector matches questions sharply.
- A larger parent gives the LLM enough context to answer properly.
- So we **search small, answer big**.

**Shared rules for all three sources:**
1. Children never cross a parent boundary.
2. Each child's text starts with a **short context header**, capped at about 20 tokens: a short document ID plus the last one or two heading levels, e.g. `[NIST SP 800-61r3 > 3.2 Detection]`. The full section path is kept in metadata for display.
3. Parents are capped at about **600 tokens**: longer sections are split at paragraph breaks into several parents with the same section path.
   - **Why 600:** with k = 5 parents the LLM reads 5 × 600 = 3,000 tokens, which is the context budget (§13.1). The LLM therefore reads whole parents, and "view full source" shows the same text the LLM saw.
   - **NIST and OWASP only (merging):** sections are processed in document order. A section under about **100 tokens** is merged forward into the following section under the same top-level heading, and merging repeats until the merged unit reaches 100 tokens or the top-level heading ends. A short section that is last under its top-level heading is merged into the previous one. Merging never crosses a top-level heading, and the 600-token cap is applied after merging. Fragments under 10 tokens (cover-page lines such as "FIPS 203") are dropped, and a short section with no neighbour under the same top-level heading stays a short parent (measured: 2,806 merges, 3,093 splits, 62 fragments dropped, 826 parents under 100 tokens). The parent records every heading path it contains (`section_paths`).
   - **MITRE cards are never merged.** One card is always one object.
4. Overlap is used only *between children of the same parent*, never between different cards or sections.
5. **The chunk size is the total encoder input:** context header + body + 2 special tokens ≤ chunk size ≤ the model's `max_seq_length`.
   - Token counts use the embedding model's own tokenizer. Security text is token-heavy: we measured about **1.8 tokens per word** on OWASP text, not the usual 1.3.
6. **No silent truncation:**
   - Oversized fenced code blocks are split at line boundaries; other oversized paragraphs (including tables) at sentences, then words; the header is kept.
   - A build-time assertion checks that the largest child fits the model: ≤ 254 tokens for MiniLM (with `max_seq_length` set to 256) and ≤ 510 for bge-small.
   - The notebook reports the header-token and child-token distributions per source.

### 9.2 NIST and OWASP (documents): one rule for every file

**Rule: every heading starts a section, and the section ends at the next heading of any level.** A section is the heading's own body text. Text before the first heading is a "preamble" section. A heading followed directly by a sub-heading has an empty body and creates no parent; its title stays in the children's section path.

| Step | NIST | OWASP |
|---|---|---|
| Find sections | **PDF bookmarks at every level**, located by their destination coordinates. A bookmark outline is used only when it is dense enough (at least about one entry per 10 pages). Otherwise numbered headings (`3.2.1 …`) are detected in the text. If neither works, the document is split by the 600-token cap alone. | Markdown headings at every level (`##` to `######`). |
| Parent | One section (capped and merged as in §9.1) | One section (capped and merged as in §9.1) |
| Children | Recursive split (paragraph → sentence → word) to the chunk setting's size and overlap | Same; fenced code blocks are kept whole when they fit, otherwise split at line boundaries; tables are treated as paragraphs; every child repeats the context header |

**Why not "deepest level only".** The data does not support it: 65 of the 144 cheat sheets go deeper than `###`, 66 of the 253 NIST PDFs (about 25% of the NIST text) have no usable bookmark outline, and in most bookmarked PDFs the deepest-level entries cover less than half of the text.

**No special cases.** SP 800-53 goes through the same rule; its bookmarks include the individual controls (AC-1, AC-2, …), so controls become sections automatically.

**The notebook reports:** how many PDFs took each path (bookmarks / numbered headings / cap only), and a parent-length histogram per path.

### 9.3 MITRE ATT&CK (records): object cards

**Parent = one card per object:**
- techniques and sub-techniques, groups, software (malware and tools), campaigns
- mitigations, tactics, data components, ICS assets

**Skipped:**
- revoked or deprecated objects
- relationship objects themselves (merged into cards)
- detection-strategy objects (their descriptions are empty) and analytic objects. **ATT&CK detection content is out of scope**, and the report says so
- matrix, identity, collection and marking objects

**Card content:**
1. **Header:** name, ATT&CK ID, type, domains, tactics, platforms, aliases ("Also known as: …")
2. **Description,** cleaned
3. **Relationship summary:** e.g. technique → "Used by groups (N): …", "Used by software (N): …", "Mitigated by: …". Groups are listed first. Long lists show the first 30 names and the total count, because some techniques have hundreds of users (T1105 has 531).
4. **Procedure examples, only on group, software and campaign cards:** one line per *uses* relationship, e.g. `T1003 OS Credential Dumping: used Cobalt Strike to carry out credential dumping using ProcDump.`

Keeping procedures on the actor's card means each sentence is stored once.

**Children:**
- A card that fits within the card limit (§9.4) is its own single child.
- Longer cards are split: description text is cut at sentences, with overlap; the procedure list is cut **between lines, without overlap**, since each line is a complete fact.
- Cards longer than the 600-token parent cap (571 of 2,436) are split into several parents, each repeating the card header: `mitre:G0007:p1` … `p9`, first line `APT28 (G0007) — part 1/9` (the most is 13 parts). Card children are then cut from these parts.

### 9.4 Chunk size and overlap experiment (two settings)

| Setting | Child size | Overlap | Purpose |
|---|---|---|---|
| **A** | 200 tokens | 30 tokens (15%) | Default: about one paragraph, so each vector covers one focused idea |
| **B** | 400 tokens | 60 tokens (15%) | Larger pieces: more context per vector, less precise matching |

- **What changes between them:** both settings use 15% overlap, so only the size changes.
- **Where the setting applies:** **NIST and OWASP prose only.**
- **Record cards have their own fixed limit:** MITRE card children are cut only when they exceed the embedding model's maximum (510 tokens for bge-small, 254 for MiniLM). They are identical in settings A and B, so experiment E1 measures chunk size on prose and nothing else.
- **Model limit:** `all-MiniLM-L12-v2` ships with `max_seq_length = 128`. We set it to **256** explicitly, and state that in the report.
  - **MiniLM runs on setting A only,** since setting B (400) exceeds 256. With the 254-token card limit, more MITRE cards are split for MiniLM than for bge-small (the notebook prints the measured share).
  - **`bge-small-en-v1.5` (512) runs on both settings.**
  - **Check after loading:** the notebook prints `max_seq_length` for each model, so no limit is assumed.

### 9.5 Data schema

`parents.parquet`

| Column | Example |
|---|---|
| `parent_id` | `nist:sp800-61r3:s0042` · `owasp:password-storage:s0012` · `mitre:T1059.001` (whole card) · `mitre:G0007:p1` (part of a split card) |
| `part` | `1/1` · `2/9` (piece number when a section or card was split by the 600-token cap) |
| `source` | `NIST` · `OWASP` · `MITRE` |
| `doc_id`, `title`, `section_path`, `category`, `date`, `url` | |
| `section_paths` | NIST/OWASP: list of every heading path merged into this parent |
| `text` | Full parent text |
| `n_tokens` | Token count |
| source-specific columns | §7.3 |

**Parent IDs for documents are ordinal** (document slug + section number). Heading text repeats inside files ("Do", "Don't", "Recommendation"), so a heading slug is not a unique ID.

`children_A.parquet`, `children_B.parquet`, `children_A_minilm.parquet` (row *i* matches row *i* of the embedding file and FAISS vector id *i*)

| File | Prose children | Card limit | Embedded with |
|---|---|---|---|
| `children_A` | 200 / 30 | 510 | bge-small |
| `children_B` | 400 / 60 | 510 | bge-small |
| `children_A_minilm` | 200 / 30 (same as A) | 254 | MiniLM |

| Column | Example |
|---|---|
| `child_id` | `mitre:T1059.001#2` |
| `parent_id` | `mitre:T1059.001` |
| `part` | `2/2` |
| `text` | Child text with its context header |
| `n_tokens`, `source`, `title`, filter fields (`doc_id`, ATT&CK type, tactics…) | |

**Row order:** children are **sorted by source** (NIST, OWASP, MITRE) before embedding. Each source is then one contiguous range of FAISS IDs, so a source restriction is a cheap ID range (§13.1).

### 9.6 Measured sizes (after deduplication; `outputs/chunk_counts.csv`)

| Source | A · bge | B · bge | A · MiniLM |
|---|---|---|---|
| NIST | 66,228 (88%) | 31,548 | 66,228 |
| OWASP | 4,933 (7%) | 2,793 | 4,933 |
| MITRE | 4,495 (6%) | 4,495 | 7,553 |
| **Total** | **75,656** | **38,836** | **78,714** |

Parents: 25,620 (NIST 19,800, OWASP 2,469, MITRE 3,351).

NIST is by far the largest source. The per-source share of the top results is measured in the evaluation (§17.2), and a source quota is added only if one source is clearly starved.

---

## 10. Embeddings

### 10.1 Models (both are used and compared)

| | `BAAI/bge-small-en-v1.5` | `sentence-transformers/all-MiniLM-L12-v2` |
|---|---|---|
| Parameters | 33M | 33M |
| Embedding dimension | 384 | 384 |
| Max input | 512 tokens | Ships with 128; we set 256; trained at 128 |
| Trained for | Retrieval (query → passage) | General sentence similarity |
| MTEB retrieval (v1) | 51.7 | ≈42 (approximate) |
| Query prefix | `Represent this sentence for searching relevant passages: ` (queries only) | None |
| License | MIT | Apache-2.0 |
| Role | Main candidate; runs on settings A and B | Proposal baseline; runs on setting A |

**Why these two:**
- **Language:** both are English models, which matches the corpus.
- **Size:** both are small enough to embed about 75,000 chunks quickly and to run on a laptop for the demo.
- **Index size:** both use the same 384 dimensions, so index size and memory are equal.
- **Benchmark expectation:** bge-small was trained for retrieval and scores about 10 points higher on retrieval benchmarks; the experiment checks whether that holds on our corpus.

**Limitation to state in the report:** MiniLM was trained on 128-token inputs and is run here at up to 256. The comparison is therefore "a retrieval model inside its range against a general model stretched past its range", not a pure test of model quality.

The final model for the web app is chosen by MRR@10 on our labelled questions, using the decision rule in §17.2: on a tie, the pre-declared default (bge-small) is kept.

### 10.2 Embedding procedure

1. Load with `sentence-transformers` on the detected device (CUDA on the PC); batch size about 256; fp32 results.
2. `normalize_embeddings=True`, so the inner product equals cosine similarity.
3. Embed child texts only (with their context headers).
4. Outputs:
   - `embeddings_bge_A.npy`, `embeddings_bge_B.npy`, `embeddings_minilm_A.npy`
   - each is float32, shape `[n_children, 384]`, 116 MB for the 75,656 children of bge_A
5. A manifest JSON records the model name, version, setting, row count, and a hash of the children file, so outdated embeddings are detected.
6. In LangChain: `HuggingFaceEmbeddings(model_name=…, encode_kwargs={"normalize_embeddings": True}, query_encode_kwargs={"normalize_embeddings": True, "prompt": "<bge query prefix>"})`. `query_encode_kwargs` *replaces* `encode_kwargs` for queries, so normalization is set in both.

---

## 11. Storage: Parquet, NumPy and ChromaDB

| Store | Holds | Purpose |
|---|---|---|
| `parents.parquet` | Parent text + metadata | What the LLM reads |
| `children_*.parquet` | Child text + metadata + `parent_id` | Row-aligned with the embeddings and FAISS ids |
| `embeddings_*.npy` | Child vectors | Indexes can be rebuilt without re-embedding (guide §3.3) |
| FAISS (`index/faiss/`) | Flat for every embedding set; IVF-Flat, IVF+PQ and HNSW for the index-study set (§12.2) | **All vector search on the answer path**, and the index study |
| **ChromaDB** (`index/chroma/`) | **One collection:** the children of the default set (bge-small, setting A), with vectors, text and metadata; rebuilt if the final choice differs (§12.2) | The persistent **vector database**: stores each child's vector, text and metadata. **Storage only**, it does no searching; for a filtered search it supplies the matching IDs (`collection.get(where=…)`) and FAISS Flat searches only those. Not loaded by the backend, which builds the same filter IDs from the children Parquet columns (§13.1) |
| BM25 (`index/bm25/`) | One `bm25s` keyword index for the same set, **one row per child, in the same row order as the children file**. For NIST and OWASP the indexed text is the child text; for MITRE it is the child plus the full card header line (name, ATT&CK ID, type, tactics, platforms) | Hybrid search. Row alignment makes the filter mask and the link to parents work |

**How ChromaDB is loaded (no second embedding pass):**
1. Create the collection with the `chromadb` client using **cosine** space (`configuration={"hnsw": {"space": "cosine"}}`, chromadb 1.x) and `embedding_function=None` (we always pass our own vectors). Chroma's default is L2. The collection is `cyber_rag_bge_A`; its metadata records the embedding set, model and children-file hash, so an outdated collection is rebuilt.
2. Add the saved `.npy` vectors with `collection.add(ids, embeddings, documents, metadatas)`, in batches no larger than `client.get_max_batch_size()`. A LangChain vector-store `add_texts` would re-embed every text, so it is not used for loading.
3. Metadata values must be scalars:
   - list fields (`domains`, `tactics`, `platforms`) are stored as `|`-joined strings in their original case, e.g. `tactics: "Execution|Persistence"`; empty values are left out, because Chroma does not accept them
4. **Nothing queries Chroma's own index.** Chroma always builds an internal HNSW graph when vectors are added (this cannot be switched off), but it is never used: all vector search goes through FAISS.
5. **Filtered search = Chroma lookup → FAISS search:** `collection.get(where={"source": "OWASP"}, include=[])` returns the matching child IDs (a metadata lookup, not a search). They are mapped to FAISS row numbers (row *i* of the children file = vector *i*), and FAISS Flat searches only those rows with `faiss.SearchParameters(sel=faiss.IDSelectorBatch(rows))`. Results are then fetched from Chroma by ID for their text and metadata.
6. **Consistency check:** vectors read back from Chroma are compared with the `.npy` rows the FAISS indexes were built from.

If the Chroma folder ever breaks after a version change, it can be rebuilt from the Parquet and NumPy files in minutes.

**BM25 tokenizer.** The default `bm25s` tokenizer drops one-character tokens and splits on punctuation, so `AC-2` becomes `ac` and `T1059.001` becomes two unrelated tokens. We use `bm25s.tokenization.Tokenizer(splitter=<our function>, lower=False, stopwords="en")`. Our function lowercases the text itself and then applies identifier patterns before falling back to ordinary words (one-character words are kept). (`bm25s.tokenize()` has no `splitter` argument, and the library lowercases before splitting, so upper-case patterns would never match.)

- **Identifiers found:** ATT&CK IDs (`t\d{4}(\.\d{3})?`), NIST control IDs such as `ac-2(1)`, and NIST publication numbers: SP (`sp 800-53r5`), FIPS (`fips 140-3`) and IR (`ir 8259`).
- **Each identifier gives two tokens, the full form and its base form,** so a shorter form typed by the user still matches: `t1059.001` and `t1059`; `ac-2(1)` and `ac-2`; `sp800-53r5` and `sp800-53`.
- **Spelling is normalised:** the optional space is removed (`sp 800-53` and `sp800-53` are the same token), and a bare `800-53` is read as `sp800-53`.
- **Control IDs are limited to the 20 SP 800-53 family prefixes** (AC, AT, AU, CA, CM, CP, IA, IR, MA, MP, PE, PL, PM, PS, PT, RA, SA, SC, SI, SR), so other strings of two letters, a hyphen and a digit are left as ordinary words.

The same function is used for the corpus and for queries. It is unit-tested with 28 cases: identifiers in their short and variant forms (spaces, `Rev. 5`, `ac-02`, PDF non-breaking hyphens), plus negative cases that must stay ordinary words (`XY-2`, a phone number, an en-dash range).

---

## 12. FAISS indexing and comparison

### 12.1 Similarity metric

Vectors are L2-normalized, and all indexes use **inner product (`METRIC_INNER_PRODUCT`)**, which then equals **cosine similarity**. Both embedding models are trained with cosine similarity. Normalized inner product and L2 distance rank results identically, but inner product gives scores directly in [-1, 1], which the UI displays.

### 12.2 Index types

Three approximate index families are compared. Exact search is the baseline they are measured against.

| Index | How it works | Parameters to tune |
|---|---|---|
| **IndexFlatIP** *(exact baseline)* | Compares the query with every vector. **Ground truth** for recall, and the index used for every filtered query. | none |
| **IVF-Flat** | k-means groups vectors into `nlist` clusters; a search checks the `nprobe` nearest clusters. Built with `faiss.index_factory(384, "IVF256,Flat", faiss.METRIC_INNER_PRODUCT)` so the coarse quantizer also uses inner product | `nlist` ∈ {64, 256, 1024}; `nprobe` ∈ {1, 2, 4, 8, 16, 32, 64} (never above `nlist`), plus 128 for `nlist` = 1024 |
| **IVF+PQ** | IVF plus product quantization: each vector is stored as a short code instead of 384 floats. Built with `"IVF256,PQ48"` and `"IVF256,PQ96"` | `m` ∈ {48, 96} (must divide 384), `nbits` = 8; the same `nprobe` sweep. One refine variant, `"IVF256,PQ48,RFlat"`, with `k_factor` ∈ {4, 10} (the default of 1 re-scores only the top k and does not improve recall); its `nprobe` is set on the inner index with `faiss.extract_index_ivf(index).nprobe = n`. The size table lists plain PQ and the refine variant (PQ codes plus full vectors) as separate rows |
| **HNSW** | A layered graph of nearest neighbours; a search walks the graph. `IndexHNSWFlat` built with `METRIC_INNER_PRODUCT` | `M` ∈ {8, 16, 32, 48}; `efConstruction` = 200; `efSearch` ∈ {10, 16, 24, 40, 64, 128, 256}. In faiss 1.16.1 an `efSearch` below k is used as it is (it is not raised to k): it is faster but can return a worse top 40, which the Recall@40 numbers show. The low values (`M` = 8, `efSearch` 10–24) are there so the curve shows a trade-off at this corpus size instead of sitting at the top |

- **How the IVF values were chosen for about 75,000 vectors:**
  - The FAISS guideline for fewer than 1 million vectors is `nlist` between 4 × √N and 16 × √N. √75,000 ≈ 274, so that is about 1,100–4,400. FAISS also asks for at least 39 training vectors per cluster, which allows at most about 1,900 clusters here. So **1024** is the guideline value, and 256 and 64 are deliberately coarser settings that show the trade-off. 4096 clusters would need about 160,000 training vectors, so that value is dropped. The factory strings in the table use 256 as the example; the configuration the app uses is chosen in §12.4.
  - We pass **all** child vectors (about 75,000) to `train()`. By default FAISS samples at most 256 training vectors per cluster, so `nlist` = 64 trains on about 16,000 vectors, 256 on about 66,000, and 1024 on all of them. That is enough, and we keep the default.
  - PQ training also gets all vectors. Each PQ sub-quantizer has 256 centroids, needs about 10,000 training vectors, and by the same default samples about 66,000 of them.
  - The notebook prints the real vector count and re-checks these two training rules before it builds anything. When the chosen configuration is rebuilt on another embedding set (setting B has far fewer NIST children), the notebook re-runs the two rules on that set's real count and drops to the next smaller `nlist` (256) if a rule fails; the report states which `nlist` was used.
- **Why IVF+PQ matters here:** Flat, IVF-Flat and HNSW all store full vectors, so their sizes are close (measured 116–147 MB). IVF+PQ is the only family that shows a real memory trade-off: 66 (PQ48) and 114 (PQ96) bytes per vector, including IDs and centroids, instead of 1,536, so 5.0 and 8.7 MB on disk instead of 116 MB (`outputs/faiss_build.csv`). The refine variant (PQ codes plus full vectors) is 121 MB. At this corpus size the saving is not needed in practice; it is measured to show the trade-off. The saving appears in the size table only: the running app always loads the Flat index as well (for filters and exact scores), so PQ saves no memory there.
- **Scope of the sweep:** the full parameter sweep runs on **one embedding set**. The pre-declared default is **bge-small, setting A**; the index study, the ChromaDB collection and the BM25 index are built on it. The other embedding sets get a Flat index only, which is all the retrieval experiments need. If the final E1/E2 results pick a different set, only the chosen configuration of each index family, the ChromaDB collection and the BM25 index are rebuilt on it (minutes; no new sweep), and the report says so. If MiniLM wins E2, the setting is A, because MiniLM has no setting-B run.
- **Fixed seed:** IVF and PQ training (including the sampling of training vectors) use a fixed random seed, and the trained index is saved, so results are reproducible and identical on the Mac.
- **Build hardware:** all indexes are built with `faiss-cpu` (portable files).

### 12.3 Measurements

For each index and parameter setting:

| Metric | How |
|---|---|
| **Recall@10 and Recall@40 vs Flat** | For each labelled evaluation question, the fraction of the Flat top-k that the index also returns. k = 40 is the smallest number of children the backend fetches |
| **Query latency** | Mean time per single query at k = 40 on **one CPU thread** (FAISS threads and BLAS both limited to 1), after a warm-up. Timing queries are the stored vectors of 1,000 randomly chosen children (fixed seed), kept in memory only. 3 passes over all 1,000 give 3,000 timings per setting (`time.perf_counter_ns`); batch throughput is all 1,000 in one call, best of 3. Results per machine in `outputs/faiss_latency.csv` |
| **Index size / memory** | File size on disk and memory used after loading |
| **Build time** | Training + adding vectors |

**Queries for recall:** the **labelled evaluation questions** (§17.1, 20 per source), embedded with the model's query instruction. Each question is searched in Flat and in each index setting, and the results are compared. No separate query set is made for recall (speed uses the in-memory child vectors above), and no LLM-generated questions are used. Recall is reported per source. The recall part of the study therefore runs once the labelled questions exist; build time, size and latency are measured as soon as the indexes are built.

**Filtered-search measurement (one extra table, on the labelled questions).** For the chosen IVF-Flat and HNSW settings, measure Recall@40 against filtered Flat search for three filters: one small source (OWASP), the large source (NIST), and one ATT&CK object type (groups, 182 cards). An earlier test on synthetic vectors showed approximate indexes losing most of their recall under selective filters. On this corpus we expect almost no loss for the NIST filter (most rows pass) and a large loss for the groups filter (very few rows pass); the table checks that. This table is the evidence for routing filtered queries to exact search (§13.1).

**Padding:** FAISS pads short result lists with label -1 (IVF with a low `nprobe`, and selective filters, both produce them). These are dropped before recall is computed or any row is looked up.

**Outputs (built):** the study indexes in `index/faiss/study/*.faiss` with `build_info.json`; `outputs/faiss_build.csv` (train, add and build time, file size and memory per index); `outputs/faiss_latency.csv` and `faiss_latency.json` (mean time and batch throughput per search setting, one block per machine); `outputs/fig_faiss_latency.png` (mean time against nprobe / efSearch per family, with Flat as reference) and `outputs/fig_faiss_size.png` (memory per index). **Added once the labelled questions exist:** a recall table and a recall-vs-latency plot per family.

### 12.4 Final index choice (written in the report)

**How the setting of each family is chosen:** from the recall–time table (Recall@10, Recall@40 against Flat and **mean** search time on one CPU thread, notebook 02 Cell 13), without a fixed threshold: for each type we keep a combination that finds nearly all results of exact search in a fraction of its time, and fits the Mac's memory comfortably. For example, IVF-Flat with all 64 clusters searched finds 100% of Flat's results but is as slow as Flat; with 16 clusters it finds 96% in under a quarter of the time. The chosen settings are written in the notebook as named constants with a one-line reason: IVF-Flat `ivf64_flat` with nprobe 16, HNSW `hnsw48` with efSearch 64, and IVF+PQ **with exact re-scoring** `ivf256_pq48` with nprobe 64 and `k_factor` 4 (the app's IVF+PQ option, the same as the RFlat variant, §13.1 step 4). Plain IVF+PQ, without re-scoring, is shown as the low-memory end of the trade-off and not offered in the app.

**Final choice:** the fastest of the three chosen settings (HNSW `hnsw48`, efSearch 64) is the app's default index for unfiltered search. Flat stays in use for filtered queries and ground truth. At this size Flat is also fast, so on dataset size alone Flat would be enough. We still set an approximate index as the default so the app demonstrates the studied trade-off, and the report says so.

**The honest conclusion to state:** at 38,836 vectors (bge, setting B), exact Flat search is already fast: 1.5 ms mean per query on one CPU thread of the build PC (k = 40, `outputs/faiss_latency.csv`; the Mac is timed when the notebook runs there). The approximate indexes take 0.02–1.5 ms mean. That is far inside an interactive budget next to the re-ranker and the LLM call. So the index study is about **measuring the trade-off** between recall, speed, memory and build time, not about fixing a speed problem. An approximate index is a choice about **scaling** (what happens at 3 million or 30 million vectors), and PQ is a choice about **memory**. The report gives the measured numbers and says which index we would pick at each scale, and why.

**What the web app offers:** Flat, IVF-Flat, IVF+PQ and HNSW all stay available in the settings panel, so the trade-off can be shown live.

---

## 13. RAG backend (FastAPI + LangChain)

### 13.1 Request pipeline (`POST /ask`)

| # | Step | Implementation |
|---|---|---|
| 1 | Receive request | JSON: `question`, `k` (**number of parents passed to the LLM**, default 5, range 1–10), `index_type` (`flat` / `ivf` / `ivfpq` / `hnsw`) with `nprobe` / `efSearch`, `sources` filter, `doc_id` filter, ATT&CK filters (object type, tactic), `use_hybrid`, `use_rerank`, `use_cache` |
| 2 | Query embedding | Same model as the index; the bge query prefix is added; normalized. **Computed once and reused** by the cache (step 3) and dense retrieval (step 4) |
| 3 | Semantic cache | See §13.3. Uses the vector from step 2 |
| 4 | Dense retrieval (FAISS) | **No filter:** search the index chosen in the UI, with its `nprobe` / `efSearch`. **Any filter active:** build one boolean mask over child rows (rows of the ticked sources; a document filter keeps only that document's rows; ATT&CK type and tactic filters apply to MITRE rows only, other ticked sources pass unchanged). Search the exact Flat index with `faiss.IDSelectorRange` when the mask is one contiguous source range, otherwise `faiss.IDSelectorBatch(np.flatnonzero(mask))`, and set `exact_fallback: true` in the response. Children are fetched until at least **20 distinct parents** are found (40 children first, then up to 200); padding labels of -1 are dropped, and if fewer than 20 parents remain the pipeline continues with what it has. **Scores:** IVF+PQ returns approximate scores, so for every candidate the cosine is recomputed as one dot product with the stored child vector (`flat.reconstruct(id)`). The `ivfpq` option fetches 4× the requested children and keeps the best by this exact score. So the app's IVF+PQ option is IVF+PQ with exact re-scoring (the same as the RFlat variant with `k_factor` 4 in §12.2), not plain PQ |
| 5 | Hybrid (BM25) | `bm25s` index with the identifier-aware tokenizer (§11) → top 40 children. The same filters apply through `weight_mask`, a 0/1 array over BM25 rows built from the same mask. **Results with a BM25 score of 0 are dropped**: the mask zeroes scores rather than removing rows, and `bm25s` pads short lists with zero-score rows. **Fusion is per parent:** each list (dense, BM25) is first collapsed to parents, a parent's rank being the rank of its best child in that list. The two parent lists are then fused by our own **weighted reciprocal rank fusion** (constant c = 60; the dense:BM25 weight is a parameter, 0.5:0.5 by default). Cosine, BM25 score and both ranks are kept per parent |
| 6 | Candidate parents | A parent's score is its fused score from step 5; each parent remembers its **best dense child**. Keep the top **20 parents** by fused score; these go to the re-ranker. There is no source quota: the per-source share of the top results is measured in the evaluation (§17.2), and a quota is added only if one source is clearly starved. The same rule is used in the app and in evaluation |
| 7 | Re-rank | Cross-encoder (`cross-encoder/ms-marco-MiniLM-L-6-v2`; `BAAI/bge-reranker-base` as the alternative), via `HuggingFaceCrossEncoder.score(pairs)`. It scores (question, parent text) pairs; parents are at most 600 tokens, so pairs longer than the cross-encoder's 512-token limit use the window around the best child. Keep the top **k** parents. The rerank score is kept |
| 8 | Context budget | Budget = k × 600 tokens (3,000 at the default k = 5), limited by the LLM provider's allowance. Whole parents are passed. Only when the budget would be exceeded is a parent trimmed to the window around its best child, and the response marks it as trimmed |
| 9 | Prompt assembly | Number the sources `[1] … [k]` with source, title, section or ID, date and URL; insert into the template (§14) |
| 10 | Generation | The chat model from the LLM settings (§15), temperature 0 |
| 11 | Citation check | Cited numbers must exist in the context. An answer with no valid citation (and no "not enough information" reply) is flagged, and the UI shows an "unsupported answer" warning. This check enforces format only; whether a cited passage really supports the sentence is measured by hand in §17.4 |
| 12 | Response | JSON: `answer`, `citations` (the `[n]` numbers used), `chunks` (the exact text sent to the LLM, source, title, section, URL, metadata, **cosine similarity**, BM25 score, fused rank, rerank score), `timings_ms` per step (dense index search, BM25, re-rank and LLM as separate numbers), `index_check` (overlap with the exact top 40 and the exact search time, when the switch is on; for `ivfpq` the overlap is measured after re-scoring), `cache_hit`, `exact_fallback`, `settings` |

**Every returned passage carries an exact cosine similarity** (guide §3.5). It is always one dot product between the query vector and the best child's stored vector. This covers passages that entered only through BM25, and it means the displayed score does not depend on the index type. A parent that entered only through BM25 has no best child from the FAISS search, so the backend computes the dot product of the query with each of that parent's stored child vectors (a handful) and takes the highest. That child is the best child for the score, the re-rank window (step 7) and trimming (step 8).

### 13.2 LangChain components

**Why LangChain is used selectively here:** LangChain's stock retrievers return documents *without* their scores (`MultiVectorRetriever`, `EnsembleRetriever` and `CrossEncoderReranker` all drop them). The guide requires the similarity scores to be returned and shown (§3.5). So the scoring core of `/ask` is written as **custom LangChain `BaseRetriever` classes** that keep every score in the document metadata. Stock LangChain components are used wherever their output is enough.

| Purpose | Component | Package |
|---|---|---|
| Embeddings | `HuggingFaceEmbeddings` (`encode_kwargs` / `query_encode_kwargs`) | `langchain-huggingface` |
| Dense retriever (answer path) | Custom `FaissParentRetriever(BaseRetriever)`: FAISS search and exact fallback → child scores → parents | `langchain-core` + `faiss` |
| Keyword retriever | Custom `Bm25sRetriever(BaseRetriever)` returning BM25 score and rank | `langchain-core` + `bm25s` |
| Hybrid | Custom weighted-RRF retriever that combines the two and keeps both scores | `langchain-core` |
| Re-ranking | `HuggingFaceCrossEncoder` (`.score()`) | `langchain-community` |
| Prompt + chain | `ChatPromptTemplate` + LCEL (`prompt | llm | StrOutputParser()`) | `langchain-core` |
| Chat model | `init_chat_model("<provider>:<model>", temperature=0)` | provider package (§15) |
| Vector database (notebook) | ChromaDB stores vectors, text and metadata; it is not wrapped as a LangChain vector store because it does no searching. Query vectors come from `HuggingFaceEmbeddings`, and FAISS searches (filters: Chroma IDs → FAISS Flat, §11) | `chromadb`, `langchain-huggingface` |

**Notes:**
- `ParentDocumentRetriever` is not used, because it re-splits documents with its own splitter.
- `LLMChainExtractor` is not used. It would add an LLM call (and a hidden prompt) for each passage.
- LangServe is deprecated, so the API is plain FastAPI (as the guide requires).
- Retrievers are called with `.invoke()`.

### 13.3 Semantic cache design (bonus)

- **Key:** a FAISS `IndexIDMap(IndexFlatIP)` of past question vectors. Each entry stores the response and its settings key (model, chunk setting, index type, k, filters, switches).
- **Hit rule:**
  - cosine ≥ threshold, **and** the same settings key, **and**
  - **the same set of identifiers** in both questions. An identifier here is any token that contains a digit, after lowercasing. That covers ATT&CK IDs (T, G, S, M, TA, C, DC), NIST control IDs (such as AC-2) and NIST SP numbers, and also names and versions such as APT28, FIPS 140-3 and TLS 1.3.
- **Why the identifier rule:** "Explain T1059.001" and "Explain T1059.003" differ by one digit and embed almost identically, so without it the cache would return the wrong answer. The same holds for APT28 and APT29, or TLS 1.2 and TLS 1.3. The benchmark in §17.5 measures how close such pairs are.
- **Threshold:** chosen from the benchmark in §17.5, not assumed. A first check with bge-small put real paraphrases between 0.76 and 0.91 and some *different* questions as high as 0.95, so no single threshold separates them cleanly. The benchmark reports the trade-off and sets the app's threshold. Until it has run, the app uses 0.90 as a placeholder: anything above 0.91 lies above every paraphrase measured so far and would give a hit rate near zero. The identifier rule and the settings key guard the lower value.
- **Storage:** in memory, with optional saving to disk; size-limited with the oldest entries evicted first.

### 13.4 Other endpoints

| Endpoint | Returns |
|---|---|
| `GET /config` | Available index types, sources, filter values (document list, ATT&CK object types and tactics), embedding model, LLM, default settings |
| `GET /parent/{parent_id}` | Full parent text and metadata (for "view full source" in the UI) |
| `GET /health` | Status, loaded indexes, device (CUDA / MPS / CPU) |

### 13.5 Startup and launch

The backend loads, once:
- the parents and children Parquet files
- the FAISS indexes for the final embedding set (Flat, IVF-Flat, IVF+PQ, HNSW)
- the BM25 index
- the embedding model, the cross-encoder, and the LLM client

Device selection follows CUDA → MPS → CPU. Nothing is embedded or trained at startup.

**One-command launch (the "deploy" deliverable).** FastAPI serves the built React `dist` folder, so the whole app starts with one script (`run.ps1` on Windows, `run.sh` on the Mac). A `README.md` gives the setup steps. Whether a local launch counts as deployment is confirmed with the instructor (§22).

---

## 14. Prompt template

The final report must contain the complete prompt template (guide §3.5). It lives in one file (`backend/prompts.py`) so the exact text can be copied into the report. This is the draft:

**System prompt**
```
You are CyberRAG, a cybersecurity knowledge assistant.
Answer the user's question using ONLY the numbered context passages provided below.
Rules:
1. Every factual statement must be supported by at least one passage; cite passages
   inline using their numbers in square brackets, e.g. [1] or [2][4].
2. Do not use any knowledge that is not in the passages. Do not guess.
3. If the passages do not contain enough information to answer, reply exactly:
   "The retrieved sources do not contain enough information to answer this question."
   and then briefly state what related information the passages do contain, if any.
4. When passages disagree, say so and cite each side.
5. Keep the answer concise and technical; use bullet points for lists of steps,
   controls or techniques.
6. Do not cite a passage number that is not in the context.
```

**User message template**
```
Context passages:
{context}

Question: {question}

Answer (with citations):
```

**How each passage is formatted in `{context}`**
```
[{n}] Source: {source} | {title} | {section_or_id} | Date: {date}
URL: {url}
{parent_text}
```

**LLM-only baseline prompt** (evaluation, §17.4)
```
You are a cybersecurity expert. Answer the following question concisely and accurately.
Question: {question}
```

Every prompt above lives in `backend/prompts.py`; the evaluation notebook imports the baseline prompt from it. That file is the single source, and it is copied into the report word for word. There is no LLM judge: answers are scored by team members (§17.4).

---

## 15. LLM options

The LLM is chosen in **one settings cell** (notebook) and **one config value** (backend), using `init_chat_model("<provider>:<model>", temperature=0)`, so switching needs no other code changes.

| Option | Free tier (checked Dec 2026; limits change, so confirm in each console) | Package | Notes |
|---|---|---|---|
| **Google Gemini** (AI Studio) | Free Gemini Flash / Flash-Lite models, no credit card; prompts on the free tier may be used for training | `langchain-google-genai` | Recommended first choice; the corpus is public, so the training caveat is acceptable |
| **Groq** | `openai/gpt-oss-120b`, `openai/gpt-oss-20b`; about 100 requests/day, 10/min, 8K tokens/min and **200K tokens/day** per model | `langchain-groq` | Very fast. A RAG call uses about 3,500–4,000 tokens, so the daily token cap allows about **50 RAG calls per day**. Fine for the demo, too tight for evaluation |
| **OpenRouter** (`:free` models) | 50 requests/day; 1,000/day after a one-time ~$10 credit purchase | `langchain-openai` (custom `base_url`) | Many free open models |
| **LM Studio (local, default on the PC and Mac)** | Unlimited, offline; default `google/gemma-4-e4b`, alternative `qwen3.5-4b` (thinking off with `reasoning_effort="none"`) | `langchain-openai` (`base_url=http://localhost:1234/v1`) | No rate limits. The notebook checks that the server runs and the model is downloaded, then loads it with an 8,192-token context (`lms load`); answers are capped at 1,024 tokens. Not available on Colab, where Gemini is the default |
| Not viable as free | Cloudflare Workers AI (not wired into the settings cell), GitHub Models (retired July 2026), Mistral (no free API), Hugging Face (no free credits), Cerebras (30-day trial) | | |

**Evaluation budget:**
- **Calls:** at least 20 in-scope questions + the out-of-scope set, × 2 conditions, is about 50–60 generation calls.
- **Provider:** prefer **local LM Studio (`google/gemma-4-e4b`)** or **Gemini's free tier** (the Colab default) for evaluation runs.
- **Setup:** every generation is cached to disk, so a re-run never spends calls twice. Both conditions use **the same model at temperature 0**.
- **Record for the report:** the exact model ID and its stated knowledge cutoff. It shows how much of the source content the LLM-only baseline could already know (§17.4).

---

## 16. Web frontend (React)

**Stack:** React (Vite) single-page app that calls the FastAPI backend. For the demo, FastAPI serves the built app (§13.5).

| Panel | Contents |
|---|---|
| **Chat** | Question box; the answer shown with clickable `[1]` `[2]` citations that highlight the matching source card. Past questions stay on screen, but **each question is answered on its own** (single-turn retrieval); the UI says so |
| **Sources** | One card per retrieved passage sent to the LLM (all k, numbered as in the prompt); cards the answer cites are marked "cited", the others "retrieved, not cited". Each card shows: source badge (NIST / OWASP / MITRE), title, section or ATT&CK ID, date, URL link, cosine similarity, BM25 score, rerank score (labelled separately), metadata (e.g. ATT&CK type and tactics), the exact text the LLM read, and "view full source" (calls `/parent/{id}`) |
| **Settings** | `k` slider (number of sources given to the LLM); index type (Flat / IVF-Flat / IVF+PQ / HNSW) with its `nprobe` / `efSearch`; source filter checkboxes; document filter; for MITRE, ATT&CK object type and tactic filters; switches for hybrid search, re-ranking and cache |
| **Diagnostics** | Time per step, each shown separately: embed, **dense index search (the chosen index only)**, BM25, re-rank, LLM, total. **Index check (a switch, on for the demo):** the backend also runs the exact Flat search and shows "overlap with exact top 40: n/40" and the Flat search time next to the chosen index's time, so the recall and latency of the chosen index and its `nprobe` / `efSearch` are visible for every unfiltered question. Also: children fetched and parents re-ranked; cache hit/miss; "exact search used (filter active)"; device in use |
| **Messages** | "Not enough information in the sources" shown clearly; an "unsupported answer" warning when the citation check fails; a friendly message if the backend or LLM is unreachable |
| **Footer** | MITRE copyright notice (§7.2) |

---

## 17. Evaluation plan

The guide (§3.7) requires four things: at least 30 hand-labelled queries; P@k, R@k and MRR; RAG vs LLM-only on at least 20 queries with a 1–5 rubric; and a comparison with the reference paper. This section delivers those four, plus the measurements each bonus item needs.

### 17.1 Labelled query set (60 questions, 20 per source)

**What a test item is:** a question **plus its answer key**: the relevant unit(s) that contain the answer, and a short gold answer used to judge correctness.

```json
{"id": "owasp-01", "source": "OWASP", "question": "...",
 "section_path": ["Password Storage Cheat Sheet", "Methods for Enhancing Password Storage", "Peppering", "Common requirements for peppering strategies"],
 "also_relevant_sections": [], "gold_answer": "...", "evidence": "<verbatim excerpt from the section>",
 "origin": "AI-drafted, human-reviewed", "reviewed_by": "<member>", "reviewed_on": "<date>"}
```

**Where the questions come from:**

| Source | Starting point | Our work | Questions |
|---|---|---|---|
| **MITRE ATT&CK** | **AttackQA** (`sambanovasystems/attackqa`, Apache-2.0): question, answer and ATT&CK ID | Check every ID is active in v20.1; keep only items whose answer text is on the labelled card; drop detection questions (out of scope, §9.3); add 2 attribution questions **with a small closed answer** (a technique used by 3–8 groups, or "which group used <tool> for <behaviour>") | 20 |
| **NIST** | **`ethanolivertroy/nist-cybersecurity-training`** (CC0): question, answer, document name | Keep items whose document is among the 251 NIST documents in the corpus and was sectioned by bookmarks or numbered headings (cap-only PDFs have no section path); find and mark the exact section; reword the question so it does not copy the PDF | 20 |
| **OWASP** | No existing dataset | Written by the team later, from the cheat-sheet sections, and checked against the files. No AI-generated questions are added | 20 |

**Hand-labelling (what makes the set "hand-labeled"):**
- A team member confirms the question, the gold unit and the evidence string for **every** item, and edits the wording so it does not copy the source. The reviewer's name and date are recorded in the file (`reviewed_by`, `reviewed_on`).
- Each member writes **2–3 questions fully by hand** (8–12 in total). They replace benchmark-derived or AI-drafted items inside the 20 per source, so the total stays 60 and the set is not purely machine-drafted.
- The report states the origin of every item.

**The evaluation unit (applies to labels and to ranked lists):**

| Source | Unit |
|---|---|
| NIST / OWASP | A section, identified by its **section path** |
| MITRE | An ATT&CK ID |

- A section split into several parents, or a group card split into parts, is **one unit**. Before any metric is computed, each ranked list is collapsed to distinct units, keeping the best rank.
- A parent is relevant if its `section_paths` contains a gold section path. Gold labels are therefore resolved **by path, after chunking**. The `relevant_parents` IDs currently in `eval/owasp_queries.jsonl` are provisional and are regenerated by this resolver.
- Evidence strings are matched after applying the same cleaning function as the corpus (4 of the 12 OWASP evidence strings contain Markdown links that cleaning removes).

**Pooling (finding other relevant units):**
1. Run four configurations: dense only, hybrid, hybrid + re-rank, and the other embedding model.
2. Take the union of their top 10 units per question.
3. One member judges every pooled unit; a second member independently judges a random 25%.
4. Report raw agreement and Cohen's κ on that sample. Freeze the pool. For any configuration added later, report how many of its top-10 units are unjudged, and judge those.

**Storage:** `eval/queries.jsonl` (all sources), built from the per-source files.

**Licences:** CTIBench is CC BY-NC-SA 4.0, AttackQA is Apache-2.0, the NIST set is CC0. All are fine for coursework and are cited in §24.

**Reference-paper subset (separate from the 60):** 10 CTI-ATE and 10 CTI-TAA items from CTIBench, the two CTIBench tasks RAGIntel used. Used only for §17.7.

### 17.2 Retrieval metrics

**Fixed evaluation setting:** every configuration fetches children until 20 distinct parents are found (40 first, then up to 200) and passes them to the re-ranker, the same as the app (§13.1 steps 4 and 6). Ranked lists are collapsed to distinct units only afterwards, for scoring. The setting is printed in every results table.

For k ∈ {1, 3, 5, 10}:
- **Precision@k:** relevant units in the top k, divided by k
- **Recall@k:** relevant units in the top k, divided by all relevant units
- **MRR@10:** mean of 1 / rank of the first relevant unit within the top 10; 0 if none is found

**Reading Precision@k.** Most questions have one relevant unit, so a perfect system scores at most 0.20 at k = 5 and 0.10 at k = 10. Every P@k value is printed next to its attainable maximum, and the report explains the cap in one paragraph.

**Reporting:**
- **Primary metric: MRR@10.** Decisions between configurations use it.
- A table **per source**, plus the macro-average over the three sources. Per-source figures (n = 20) are descriptive only.
- **Per-source share of the top results:** for each configuration, a 3 × 3 table of the question's source against the source of the 20 candidate parents and of the top 5. A source quota is added only if one source is clearly starved.
  - **"Clearly starved" is defined before any run:** for some source, the gold unit is in the source-filtered top 10 (the "oracle filter" row of E4) but missing from the unfiltered 20 candidates, on 5 or more of that source's 20 questions.
  - The gap between source-filtered and unfiltered Recall@10 / MRR@10 per source is reported as the cost of crowding.
  - **First checked at the dense-only evaluation in week 4** (§20.1), so a quota, if needed, is not a late addition.
- **Statistics:** a paired bootstrap 95% confidence interval on the MRR@10 difference. **Decision rule:** if the interval includes 0, the configurations are tied and we keep the pre-declared default (bge-small, setting A); for E3 and E4 that means the simpler pipeline.
- **Stated limitation:** configuration choices and reported scores use the same 60 questions (no held-out set). With 60 questions (40 for E1) the intervals are wide, so only large differences can be told apart; the report gives the interval widths.

### 17.3 Retrieval experiments

| Experiment | Compares | Shows |
|---|---|---|
| E1 Chunk setting | bge-small: setting A (200/30) vs B (400/60), on the 40 NIST and OWASP questions (cards are identical in both) | Justifies chunk size and overlap (guide §3.3) |
| E2 Embedding model (bonus) | bge-small vs MiniLM-L12 on setting A | Picks the final model |
| E3 Re-ranking (bonus) | Best config with vs without cross-encoder | **P@1, P@3 and P@5 before and after**, the gain the bonus asks for |
| E4 Hybrid (bonus) | Dense only → + BM25. A source-filter row is reported separately and labelled **"oracle filter (upper bound)"**, since it assumes the user picked the right source | Value of keyword search |
| E5 Index type | Flat vs IVF-Flat vs IVF+PQ vs HNSW (final parameters) on the labelled queries, reported twice: **dense only** (BM25 and re-ranking off) and **full pipeline** | Whether approximate search changes retrieval quality on its own, and whether the rest of the pipeline absorbs the difference |

### 17.4 Answer quality: RAG vs LLM-only

- **Questions:**
  - **20 in-scope questions** (7 NIST, 7 MITRE and 6 OWASP, taken from §17.1), each scored on all three criteria.
  - **A separate set of about 7 out-of-scope questions** to test the "not enough information" behaviour, including 2 questions about specific CVE records, which the corpus does not hold. Reported on their own, as counts (e.g. "6 of 7 abstained"), and **not** counted toward the 20.
- **Systems:** (a) full RAG pipeline; (b) LLM-only baseline prompt (§14). Same model, temperature 0.
- **Rubric (1–5 each), as the guide words it:**
  - **Correctness:** is the answer factually right, judged against the question's gold answer?
  - **Groundedness (faithfulness to the retrieved context):** is every claim in the answer supported by the passages that were retrieved for that question? For RAG these are the passages it was given. The LLM-only answer is checked against **the same retrieved passages**, which shows how much of an unassisted answer the sources can back up. The report states this method.
  - **Relevance:** does it answer the question asked?
- **Citation accuracy (RAG only, reported separately):** the share of cited sentences whose cited passage really supports them.
- **Abstention scoring:** in scope + refusal → correctness 1.
- **Scorers:** two team members score independently. For the three rubric criteria, the `[n]` markers are stripped from the RAG answers and the two answers to each question are shown in random order with the retrieved passages, so the scorer is not told which system wrote which (a refusal still reveals the RAG system; the report notes this). Citation accuracy is scored afterwards with the markers restored. Agreement is reported as quadratic-weighted κ and the share of scores within one point.
- **Report:** the two raters' mean per criterion and per system, a paired bootstrap interval on the difference, win / tie / loss counts, and examples of wins, losses and hallucinations.
- **Where RAG is expected to help most:** questions that need exact details, such as ATT&CK procedure examples and the exact wording of NIST controls. The chosen model's knowledge cutoff is recorded (§15).

### 17.5 Semantic cache benchmark (bonus)

- **Workload (50 questions, written by hand):** 20 paraphrases of earlier questions, **10 identifier swaps** (the same wording with a different ATT&CK ID, NIST control ID or SP number, or a different name or version number such as APT28 / APT29, FIPS 140-2 / 140-3, TLS 1.2 / 1.3), **10 same-topic, different-intent pairs** ("prevent SQL injection" vs "detect SQL injection", Java vs PHP), and 10 new questions.
- **Baselines:** no cache, and an exact-string-match cache.
- **Report:** hit rate on the 20 paraphrases, false-hit rate on the 20 negatives, and p50 / p95 latency for hit vs miss, at thresholds from 0.80 to 0.98, with and without the identifier rule (§13.3). Settings are held fixed.

### 17.6 PC vs Mac check

- **What we run:** the 60 labelled questions on the PC and the Mac, with the same index files and settings.
- **What we report:** the share of questions with identical top-k parent IDs, and the largest score difference.
- **What we expect:** identical rankings. Tiny floating-point differences can only swap near-tied results.

### 17.7 Comparison with RAGIntel

The two studies use different corpora, questions and metrics, so the comparison is **indicative, not direct**. The report says so plainly.

- **A number on the paper's own tasks:** on the 20 CTI-ATE / CTI-TAA items, we compute context precision with the **RAGAS formula** (rank-weighted: the mean of precision@i at each relevant rank) at k = 3, using our human relevance labels. RAGIntel's figure is LLM-judged, so ours is labelled "RAGAS-formula context precision, human labels".
- **Attribution:** the CTI-TAA items show whether procedure lines on actor cards help attribution-style retrieval. If time allows, repeat with procedure lines removed from the group cards.

We discuss:
- the differences in corpus, metrics and retrieval design
- RAGIntel's finding that RAG was only comparable to standalone LLMs, against our RAG vs LLM-only result
- its low factual correctness despite retrieval, against our correctness and groundedness scores
- the failure cases we observed (vague questions, multi-hop questions, one source crowding out another, questions about specific CVE records that the corpus does not hold)

---

## 18. Bonus items

| Bonus (guide §4) | Our implementation | Measured by |
|---|---|---|
| Hybrid search (BM25 or metadata filter + vectors) | `bm25s` (identifier-aware tokenizer) + FAISS fused by weighted RRF; metadata filters (source, document, ATT&CK type and tactic) through FAISS ID selectors on the exact index | E4 |
| Cross-encoder re-ranker with P@k gain | Cross-encoder on the top 20 parents → top k | E3 (P@1, P@3, P@5 before and after) |
| Comparison of two embedding models | bge-small-en-v1.5 vs all-MiniLM-L12-v2 | E2 |
| Apache Spark | A Spark job that reads the documents Parquet, cleans text with a `pandas_udf`, removes exact duplicates with a SHA-256 column and `dropDuplicates`, and runs `MinHashLSH` near-duplicate detection on all chunks (rows with an empty shingle vector are filtered out first, because `MinHashLSH` rejects all-zero vectors). If the job is finished before the final evaluation runs, the final build uses its output (`DEDUP_ENGINE = spark`, §8.3): children, embeddings and indexes are rebuilt once from it. If it is finished later, the report presents it as a comparison run and says the pipeline used `datasketch`. Run in Colab or WSL, not native Windows | Run time against `datasketch`, and the overlap of the two duplicate-pair sets |
| Semantic caching layer | FAISS index of past question embeddings, with the identifier rule (§13.3) | §17.5 |

---

## 19. Project folder structure

```
D:\cyber_rag_cse488\
├── .venv\                          Python 3.11 environment
├── dataset\                        raw data (read-only)
│   ├── datasets--ethanolivertroy--nist-publications-raw\   NIST PDFs
│   ├── CheatSheetSeries\           OWASP (cheatsheets\*.md)
│   └── data\attack-stix-data\      MITRE ATT&CK STIX (latest files)
├── data\processed\                 documents / parents / children Parquet
├── models\                         Hugging Face cache (HF_HOME)
├── index\
│   ├── embeddings\                 *.npy + manifest.json
│   ├── faiss\                      flat_<set>.faiss per embedding set; study\ = IVF-Flat / IVF+PQ / HNSW on bge_A (+ build_info.json)
│   ├── chroma\                     ChromaDB persistent folder (one collection)
│   └── bm25\                       bm25s index for the default set (bge_A\)
├── eval\                           owasp_queries.jsonl, queries.jsonl, labels, results CSV, plots; llm_cache\ (generate() answer cache)
├── outputs\                        figures and tables for the report
├── notebooks\
│   ├── 01_build_pipeline.ipynb     setup → parse → clean → chunk → embed → store → index study
│   └── 02_evaluation.ipynb         retrieval, answer and cache evaluation
├── backend\                        FastAPI app (main.py, rag.py, prompts.py, config.py)
├── frontend\                       React (Vite) app
├── docs\
│   ├── PROJECT_PLAN.md             this document
│   ├── ragintel_summary.md         one-page paper summary (M1)
│   ├── contributions.md            per-member activity log
│   └── ai_prompts\                  full generative-AI prompt log (one file per session and member)
├── README.md                       setup and launch steps
├── run.ps1 / run.sh                one-command launch (Windows / Mac)
├── requirements.txt                shared pinned versions (PC and Mac)
├── requirements-cuda.txt           PyTorch CUDA build for the Windows PC
└── .env                            API keys (never committed or shared)
```

**Notebook 01, cell plan (every step skips itself when its output exists):**
- **§0 Setup:** paths, Colab detection, package check, hardware detection, automatic garbage collection, settings, LLM settings cell
- **§1 Parse:** the three sources → `documents.parquet`, with the data-profile counts
- **§2 Clean + document-level deduplication:** cleaning report, `dedup_report.csv`
- **§3 Chunk:** parents, children A, B and A-MiniLM; chunk-level deduplication (`dedup_report_chunks.csv`); checks and histograms
- **§4 Embed:** bge A and B, MiniLM A
- **§5 Store:** Flat indexes, ChromaDB collection, bm25s index
- **§6 FAISS study:** build IVF-Flat / IVF+PQ / IVF+PQ+refine / HNSW (`index/faiss/study/`, `faiss_build.csv`); time 79 search settings at k = 40 on one thread (`faiss_latency.csv`, speed and size figures). Recall vs Flat, the filtered-recall table and the final choice come later, on the labelled questions

---

## 20. Timeline, build order and cut line

### 20.1 Milestones

| Week | Work | Milestone and deliverable | Due date |
|---|---|---|---|
| W1 | Sources documented; **Mac install check** (§6.2); **thin end-to-end slice** (§20.2) | **M1:** problem statement, paper presentation and one-page summary, **dataset and collection report** (covers the three sources) | **TODO** (from instructor) |
| W2 | NIST parser (bookmarks and headings), added to the OWASP + MITRE slice; cleaning for all three sources; **start writing and reviewing the 60 questions** | | |
| W3 | Deduplication and chunking (settings A and B); questions finished by section path | | |
| W4 | Embeddings (2 models), Flat indexes, ChromaDB and BM25 on the default set; first P@k / R@k / MRR on dense-only Flat, including a first look at E1 and E2 and the first per-source check (§17.2) | **M2:** text pipeline (cleaning, deduplication, chunking, embedding) | **TODO** |
| W5 | FAISS study: IVF-Flat, IVF+PQ, HNSW builds and speed / size sweeps; recall vs Flat and the filtered-recall table on the labelled questions; **index comparison report** | **M3:** index build and comparative evaluation report | **TODO** |
| W6 | FastAPI backend (Tier 1), then hybrid and re-ranking; **React frontend starts** | | |
| W7 | Pooling and final labels; experiments E1–E5; RAG vs LLM-only scoring; cache and Spark | **M4:** RAG backend and retrieval evaluation (P@k, R@k, MRR) | **TODO** |
| W8 | Final report; demo rehearsal on the Mac with the network off; backup demo video | **M5:** web app, final demo, project report | **TODO** |

**The due dates are not known yet.** Get the real M2–M5 dates from the instructor first, then re-plan backwards from the M5 date. If the remaining time is shorter than eight weeks, the cut line below decides what is dropped.

### 20.2 Build order and cut line

**Week 1: a thin end-to-end slice.** Before building any stage in full, run the whole chain on the two small sources, **OWASP + MITRE** (about 10,000 chunks, no PDF parsing): parse → chunk → embed → Flat index → `/ask` → a bare React page that shows an answer with sources. **NIST is added next** (week 2); it is the largest source and its PDFs are the hardest to parse. The slice proves the design, exposes integration problems early, and gives every member something working to build on.

**Tier 1: must exist before anything else (covers every mandatory guide item).**
1. Parse, clean, deduplicate and chunk all three sources
2. Embed with bge-small on setting A; Flat index; load the one ChromaDB collection from the saved vectors (no second embedding pass)
3. Index study: IVF-Flat vs IVF+PQ vs HNSW against Flat
4. FastAPI `/ask`: dense retrieval, prompt, citations, scores
5. React UI: chat, source cards with scores, settings (k, index type)
6. 60 labelled questions; P@k, R@k, MRR
7. Chunk setting B (experiment E1)
8. RAG vs LLM-only on 20 questions
9. Report, including the comparison with RAGIntel and the AI-prompt appendix

**Tier 2: bonus items, in order of value for effort.**
1. Second embedding model (E2): one more embedding run
2. BM25 hybrid (E4)
3. Cross-encoder re-ranking with the P@k gain (E3)
4. Semantic cache and its benchmark
5. Spark job

**Tier 3: only if everything above is finished.** The PC vs Mac check as a written result, `bge-reranker-base` as a second re-ranker.

**Removed from v1.2:** the compression experiment (E6), the FAISS vs ChromaDB experiment (E7), two of the three ChromaDB collections, the LLM judge, and the stock-LangChain teaching demo. None of them maps to a guide requirement or a bonus item.

### 20.3 Team responsibilities

The guide requires each member's contribution in the final report. Assign an owner per stage now, and keep a short per-member log in `docs/contributions.md` from week 1.

| Area | Owner | Support |
|---|---|---|
| Data collection, parsing, cleaning, deduplication (incl. Spark) | **TODO** | |
| Chunking, embeddings, ChromaDB | **TODO** | |
| FAISS index study and report | **TODO** | |
| FastAPI backend, retrieval, re-ranking, cache, prompts | **TODO** | |
| React frontend and demo | **TODO** | |
| Labelled queries, evaluation, comparison with RAGIntel | **TODO** (two members label and score) | |
| Final report editing | **TODO** | |
| AI prompt appendix | Miskat copies each session's full prompts into `docs/ai_prompts/`; every other member does the same for their own AI chats | |

---

## 21. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Deadlines unknown, no code yet | Get the dates first; thin slice in week 1; Tier 1 before any bonus (§20.2) |
| NIST (about 87% of the chunks) crowds out OWASP and MITRE | Per-source share of the top results measured in the evaluation (§17.2); source filter in the UI; a quota is added only if one source is clearly starved (rule in §17.2) |
| Selective filters can destroy recall on approximate indexes | Every filtered query runs exact FAISS Flat search over only the matching IDs (`IDSelectorBatch`), so approximate-index recall loss never applies; the filtered-recall table (§12.3) shows the loss that is avoided |
| Free-tier LLM rate limits during evaluation | Throttle calls; cache generations to disk; use LM Studio locally (no rate limit) as a fallback; same model for both conditions |
| `langchain-community` is archived | Pin version 0.4.2; we use only its cross-encoder wrapper |
| BM25 default tokenizer breaks security identifiers | Custom identifier-aware tokenizer, unit-tested (§11) |
| `faiss-cpu` wheel needs macOS 15; `torch` + `faiss-cpu` OpenMP conflict on the Mac | Check the Mac's macOS version and pin a common version; run the import-and-search test in week 1 (§6.2) |
| Cross-encoder reads at most 512 tokens | Parents are at most 600 tokens; longer pairs use the best-child window (§13.1) |
| Losing AI prompts needed for the appendix | Each member copies their full prompts into `docs/ai_prompts/` after every session, not only at the end |
| FAISS GPU builds are not available on Windows | Embed on the GPU with sentence-transformers; build indexes with `faiss-cpu` (fast enough at this size, and portable) |
| PDF extraction errors (tables, two-column layouts); thin or missing bookmarks | Bookmark quality gate with a numbered-heading fallback; header/footer removal; spot-check samples; the notebook reports which path each PDF took (§9.2) |
| Spark setup on Windows (Java, winutils) | Run the Spark job in Colab or WSL; `datasketch` remains the fallback |
| Different results on PC and Mac | Same files, versions and settings; fp32 queries; check in §17.6 |
| Hallucinated or uncited answers | Strict prompt; citation check with a visible warning; "not enough information" path |
| Demo fails (network, rate limit) | Rehearse on local LM Studio (`google/gemma-4-e4b`) with the network off; record a backup video |

---

## 22. Open decisions

| Decision | Options | Status |
|---|---|---|
| Milestone due dates | From the instructor | **Open: needed first** |
| Team responsibilities | Fill in §20.3 | Open |
| One-page paper summary | Write `docs/ragintel_summary.md` from the paper PDF; verify the figures marked (verify) in §3 | Open (to do later) |
| LLM provider and model | LM Studio (`google/gemma-4-e4b`; alternative `qwen3.5-4b`) / Gemini / Groq / OpenRouter | Default decided: LM Studio locally, Gemini in Colab (one-line change, §15) |
| Demo Mac's macOS version | Decides the `faiss-cpu` pin | Open (check in week 1) |
| Final embedding model for the app | bge-small-en-v1.5 vs all-MiniLM-L12-v2 | Decided by experiment E2 |
| Final chunk setting | A (200/30) vs B (400/60) | Decided by experiment E1 |
| Final default index | IVF-Flat / IVF+PQ with re-scoring / HNSW, chosen from the recall–time table | Decided by §12.4: HNSW (`hnsw48`, efSearch 64) |
| Cross-encoder model | ms-marco-MiniLM-L-6-v2 (fast) vs bge-reranker-base (stronger) | Default ms-marco |
| Index families | IVF-Flat vs IVF+PQ vs HNSW, against the exact Flat baseline | **Decided** |
| NIST collection | The 254 PDFs are the complete repository; 253 are parsed (Spanish SP 800-207 excluded) and 251 remain after deduplication | **Resolved** |

**Questions to confirm with the instructor (one message; record the answers here and quote them in the report):**

| Question | Why it matters | Answer |
|---|---|---|
| What are the M2–M5 due dates? | The whole schedule | |
| On what date was the topic approved and the paper presented? | Guide §3.1 requires instructor approval; record it here and in the M1 report | |
| We removed the NVD / CVE dataset; the corpus is now NIST + OWASP + MITRE ATT&CK (about 75,000 chunks). Is that acceptable against the approved topic? | Guide §3.1 approval and the M1 dataset report | |
| Under which heading should ChromaDB be reported for credit? | The instructor said a vector database earns credit; it is not in the written guide, so record the remark here | |
| Does a local one-command launch count as "deploy"? | Learning outcome 5 | |
| May the full AI-prompt transcripts be submitted as a linked archive? | The appendix will be very long | |

---

## 23. Final report checklist

The guide (§5) requires the final report to contain:

- [ ] Problem statement and reference paper summary (§2, §3)
- [ ] Dataset description: sources, licenses, language, size, collection and cleaning methodology (§7, §8)
- [ ] System architecture (§5)
- [ ] Preprocessing and chunking choices, with the chunk-size experiment (§8, §9, E1)
- [ ] Embedding model justification and comparison (§10, E2)
- [ ] FAISS index comparison and final choice (§12)
- [ ] RAG design (§13)
- [ ] Evaluation results with discussion (§17)
- [ ] Limitations and failure cases
- [ ] **Full prompts:**
  - the RAG and baseline prompts (§14)
  - **every generative-AI prompt used to develop the tool, in full**, including all chats with AI assistants (such as Claude) for planning, design and code, and the prompts behind this plan document, its audits and any automated agent workflows
  - **How the log is kept:** Miskat copies each session's full prompts into `docs/ai_prompts/` personally (one file per session), with a short note on what was generated and how the team checked it. Every other member does the same for their own AI use. Prompts must not be summarized or excerpted.
- [ ] Contribution of each team member (from the responsibility table in §20.3 and `docs/contributions.md`)
- [ ] References (papers, datasets, models, libraries, reused code)

---

## 24. References

1. Alhuzali, A. (2025). LLM-powered threat intelligence: a retrieval-augmented generation approach for cyber attack investigation. *PeerJ Computer Science* 11:e3371. https://doi.org/10.7717/peerj-cs.3371. Code: https://github.com/AbeerAlhuthali/RAGIntel (Apache-2.0).
2. NIST Computer Security Resource Center publications; Hugging Face dataset `ethanolivertroy/nist-publications-raw` (commit `85815d5`).
3. OWASP Cheat Sheet Series, https://cheatsheetseries.owasp.org (CC BY-SA 4.0).
4. MITRE ATT&CK, STIX 2.1 data, https://github.com/mitre-attack/attack-stix-data (version 20.1).
5. BAAI `bge-small-en-v1.5`, https://huggingface.co/BAAI/bge-small-en-v1.5.
6. `sentence-transformers/all-MiniLM-L12-v2`, https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2.
7. FAISS, https://github.com/facebookresearch/faiss.
8. ChromaDB, https://www.trychroma.com.
9. LangChain, https://docs.langchain.com.
10. CTIBench (two of its tasks, CTI-ATE and CTI-TAA, were used by RAGIntel; a subset is reused in §17.1), arXiv:2406.07599, https://huggingface.co/datasets/AI4Sec/cti-bench (CC BY-NC-SA 4.0).
11. `bm25s`, https://github.com/xhluca/bm25s.
12. Cross-encoder `cross-encoder/ms-marco-MiniLM-L-6-v2`, https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2.
13. AttackQA, arXiv:2411.01073, https://huggingface.co/datasets/sambanovasystems/attackqa (Apache-2.0).
14. NIST cybersecurity training dataset, https://huggingface.co/datasets/ethanolivertroy/nist-cybersecurity-training (CC0-1.0).
15. RAGAS context precision (formula used in §17.7), https://docs.ragas.io.
16. Generation LLM: `google/gemma-4-e4b` via LM Studio (local default; alternative `qwen3.5-4b`) and Gemini (Colab default). **TODO:** knowledge cutoff and model card URL of the model used for the reported results.
17. `BAAI/bge-reranker-base`, https://huggingface.co/BAAI/bge-reranker-base (only if used).

---

## Appendix A. OWASP test questions (first set)

No existing dataset covers the OWASP Cheat Sheets, so these questions were written from the cheat sheet text.
They are earlier drafts made with AI assistance (prompts to be saved in `docs/ai_prompts/`), kept in `eval/owasp_queries.jsonl` for reference. **Since v1.5 the 20 OWASP questions are written by the team (§17.1);** a draft below is used only if a team member rewrites or approves it and records the reviewer in the file. The two records still marked `spare` in the file (owasp-11 and owasp-12) are to be switched to `primary`. The full records, including the evidence quotes, are in `eval/owasp_queries.jsonl`.
Gold sections are identified by their heading path. Several of these sections are short and will be merged with a neighbour under the merge rule in §9.1 (rule 3); the resolver in §17.1 handles that. Consider replacing 2–3 items with harder ones (a question spanning two cheat sheets, one with no distinctive keyword, one answered from a table).

| ID | Question | Answer section (cheat sheet > section) | Gold answer |
|---|---|---|---|
| owasp-01 | If the secret pepper our app mixes into password hashes gets leaked, what do we need to do about it, and why can't we just rotate it to a new value in the background? | Password Storage Cheat Sheet > Common requirements for peppering strategies | A compromised pepper must be changed. Because a pepper cannot be changed without knowing each user's password, every user whose password was protected by the old pepper has to be forced to reset their password. |
| owasp-02 | Why is escaping user input myself before putting it into a SQL string not considered a reliable defense against injection? | SQL Injection Prevention Cheat Sheet > Manually escaping (STRONGLY DISCOURAGED) (+1 more relevant section) | Manual escaping is error-prone and tries to do what the database driver normally does through parameter binding. It can fail because SQL escaping rules are not always straightforward, different SQL dialects have different rules, and some database configuration (such as MySQL NO_BACKSLASH_ESCAPES) can change escaping behavior. Use parameterized queries instead. |
| owasp-03 | I need to change an element's styling at runtime based on user-supplied input in JavaScript. What's the safe way to do that without opening an XSS hole? | Cross Site Scripting Prevention Cheat Sheet > Output Encoding for “CSS Contexts” | Do not put untrusted data straight into CSS source. Use a CSSOM API such as element.style.setProperty() with a fixed property name, and only allow values from an allowlist made for that property. Properties that can load resources, such as background-image, also need their URLs checked against the schemes and destinations the application allows. |
| owasp-04 | Which cookie name prefix should I use for my session ID cookie, and what requirements does the browser enforce for that prefix? | Session Management Cheat Sheet > Cookie Name Prefixes | Use the __Host- prefix, which is the one recommended for session IDs. The browser requires the cookie to be set with Secure, to have no Domain attribute, and to use Path=/. This prevents subdomain forgery and HTTPS downgrade attacks. The __Secure- prefix only requires Secure and should be used only when subdomains need to share the cookie. |
| owasp-05 | When I lock accounts after too many bad logins, should I count the failures per IP address or per user account, and why? | Authentication Cheat Sheet > Account Lockout | Count the failures per account, not per source IP. If the counter is tied to the IP, an attacker can keep guessing by spreading login attempts across many different IP addresses. |
| owasp-06 | My server uses the Sec-Fetch-Site header to block forged requests, but some older browsers don't send it. How should the server handle requests where that header is missing? | Cross-Site Request Forgery Prevention Cheat Sheet > How to treat Fetch Metadata headers on the server-side (+2 more relevant sections) | Pick a fallback based on risk and compatibility needs. Fail-safe, recommended for sensitive endpoints, treats the missing header as unknown and blocks the request. Fail-open, which puts compatibility first, falls back to standard origin verification, CSRF tokens and/or extra validation. |
| owasp-07 | My backend only calls a few known partner hosts, and I check the hostname the user sends against my approved list. How should I do that string comparison so a lookalike attacker domain can't sneak through? | Server-Side Request Forgery Prevention Cheat Sheet > Domain name | Convert both the incoming domain name and every approved entry to lowercase ASCII with a locale-independent operation, then require exact equality. Do not use substring or suffix matching, because that could let an attacker-controlled domain match an approved one. |
| owasp-08 | What are the options for where to save user-uploaded files, and how do they rank from most to least secure? | File Upload Cheat Sheet > File Storage Location (+1 more relevant section) | Most secure is a separate host, which fully segregates the user-facing application from upload handling and storage. Next is outside the webroot, with only administrative access allowed. Least preferred is inside the webroot with write-only permissions, adding controls such as internal IP or authorized-user checks if read access is needed. |
| owasp-09 | My database lets each account have only a single valid password at a time. How should an automated rotation be sequenced so the app isn't locked out, and what should happen if the new password fails testing? | Secrets Management Cheat Sheet > 2.4.1 Architectural Patterns for Automated Rotation (+1 more relevant section) | Prefer overlapping credentials or separate identities if possible. Otherwise, an authorized orchestrator stages a pending credential in the secrets manager (checking the request is authorized and that it matches the intended secret, service and identity), then updates the backing service, tests authentication, and only after a successful test promotes that version and signals consumers to refresh. If the test fails, do not promote it; because the old credential may already be invalid, recover through an out-of-band account, a break-glass workflow, or a supported credential-reset procedure. |
| owasp-10 | We want operators to be able to turn our application's log verbosity up or down. What safeguards should that feature have? | Logging Cheat Sheet > Customizable logging | The default level must give enough detail for business needs. It must not be possible to turn off application logging completely, or to turn off logging of events needed for compliance. Changes to the level must either be made by the application itself using an approved algorithm or go through change management, and the logging level must be checked periodically. |
| owasp-11 | My Java class has to be Serializable only because its parent class is, but I never want it rebuilt from incoming bytes. How can I block that? | Deserialization Cheat Sheet > Prevent Deserialization of Domain Objects | Declare a readObject() method with a final modifier in the class that always throws an exception (for example, an IOException saying it cannot be deserialized). Any attempt to deserialize the object then fails. |
| owasp-12 | If I set CSP with an HTML meta element instead of an HTTP response header, which protections do I lose compared to the header? | Content Security Policy Cheat Sheet > 3. Content-Security-Policy Meta Tag (+2 more relevant sections) | Most features, including full XSS defenses, still work with the meta tag. But you cannot use framing protections (frame-ancestors), sandboxing, or a CSP violation logging endpoint (report-to). |

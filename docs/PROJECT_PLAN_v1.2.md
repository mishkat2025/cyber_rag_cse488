# CyberRAG: A RAG-Based Cybersecurity Knowledge Assistant

**Project plan and system design**

| Item | Detail |
|---|---|
| Course | CSE488 – Big Data Analytics, East West University, Fall 2026 |
| Instructor | Dr. Mohammad Rezwanul Huq |
| Team | Abu Zafar Mohammad Billah Miskat (2022-2-60-027), Alisha Khan Ushna (2023-1-60-211), Nafis Ahmed Ronim (2022-2-60-097), Aniruddho Manab Deb (2022-3-60-153) |
| Reference paper | *LLM-Powered Threat Intelligence: A Retrieval-Augmented Generation Approach for Cyber Attack Investigation* (RAGIntel). Full citation: **TODO** (authors, venue or arXiv ID, year, URL) |
| Document status | Planning document, version 1.2 (2026-12-16). It records every design decision made so far, and the items still open. Version 1.1 added the fixes from an independent review against the course guide and for technical accuracy; version 1.2 adds the evaluation datasets (§17.1) and the OWASP test questions (Appendix A). |
| Project folder | `D:\cyber_rag_cse488` |

---

## Contents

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
20. [Timeline and milestones](#20-timeline-and-milestones)
21. [Risks and mitigations](#21-risks-and-mitigations)
22. [Open decisions](#22-open-decisions)
23. [Final report checklist](#23-final-report-checklist)
24. [References](#24-references)
25. [Appendix A. OWASP test questions](#appendix-a-owasp-test-questions-first-set)

---

## 1. Summary

We are building a web-based question-answering assistant for cybersecurity. Its answers come from four public knowledge sources:

| Source | What it contributes |
|---|---|
| **NIST** | Security standards and controls |
| **OWASP Cheat Sheets** | Secure development practice |
| **MITRE ATT&CK** | Attacker tactics, techniques, groups and software |
| **NVD** | Specific CVE vulnerability records |

**How it works:**
- **Text processing:** text is cleaned and deduplicated, then split into **parent–child chunks**.
- **Embeddings:** chunks are embedded with **two sentence-embedding models**, which we compare: `bge-small-en-v1.5` and `all-MiniLM-L12-v2`.
- **Storage:** vectors live in **FAISS** indexes (Flat, IVF, HNSW), which do all retrieval when answering, and in a **ChromaDB** vector database, which is the persistent store for browsing, filtered search and comparison.
- **Answering:** a **FastAPI + LangChain** backend retrieves the most relevant chunks with FAISS (plus BM25), re-ranks them with a cross-encoder, and asks an LLM to answer *only* from those chunks, citing them.
- **Interface:** a **React** chat interface shows the answer, the cited sources and their scores, plus the retrieval settings.

**Build and demo machines:**
- Everything heavy (embedding, index building) runs once on a Windows PC with an NVIDIA RTX 4060 Ti.
- The finished system runs unchanged on an Apple Silicon MacBook for the live demo.

**Expected corpus size:** about 265,000 child chunks. That is well above the course minimum of 5,000 and the recommended 10,000. Every non-rejected NVD CVE is kept as its own card.

---

## 2. Problem statement

Cybersecurity knowledge is scattered across sources that differ in format and purpose:
- long standards documents (NIST PDFs)
- practical guides (OWASP Markdown)
- a structured threat knowledge graph (MITRE ATT&CK STIX JSON)
- a database of hundreds of thousands of vulnerability records (NVD JSON)

**Why this is hard for analysts and students:**
- **Manual search is slow.** They must search each source separately and connect the results by hand.
- **Standalone LLMs are unreliable here.** They hallucinate, their knowledge is out of date, and they cannot cite where an answer comes from.

**Goal:** a single assistant that:
1. accepts a natural-language cybersecurity question;
2. retrieves the most relevant passages from all four sources;
3. generates an answer grounded only in those passages, with numbered citations;
4. says clearly when the sources do not contain enough information;
5. shows the user the evidence (sources, metadata, similarity scores) and lets them change retrieval settings.

---

## 3. Reference paper: what we adopt and what we change

**RAGIntel in brief:**
- **Knowledge base:** MITRE ATT&CK pages only, saved as HTML, covering 7 threat-intelligence categories.
- **Chunking:** hierarchical parent–child, with 2,000-character parents (200 overlap) and 500-character children (50 overlap).
- **Embeddings:** `nomic-embed-text-v1.5`.
- **Retrieval:** hybrid FAISS + BM25. Results are merged and deduplicated to a top 10, re-ranked with FlashRank, then compressed to the top 3.
- **Generation:** zero-shot prompts to GPT-4o mini, GPT-3.5 Turbo, BART-base and Flan-T5-small, at temperature 0.
- **Evaluation:** 339 queries from CTIBench (CTI-ATE, CTI-TAA, CTI-ATTACK), scored with 6 RAGAS metrics.

**Their findings:**
- Retrieval is useful, but quality depends heavily on the dataset: attribution queries reached a context precision of only 0.091.
- Answers were highly relevant (about 0.83), but factual correctness stayed low (about 0.15).

| Aspect | RAGIntel | Our project | Adopted / changed |
|---|---|---|---|
| Sources | MITRE ATT&CK only | NIST + OWASP + MITRE ATT&CK (STIX) + NVD | **Changed:** broader coverage |
| Corpus | 7 categories | About 265,000 child chunks with metadata | **Changed:** much larger |
| Chunking | Parent–child by character count | Parent–child by **document structure** (sections and cards), children measured in tokens | **Adopted** the idea, **changed** how parents are defined |
| Embeddings | nomic-embed-text-v1.5 | bge-small-en-v1.5 **vs** all-MiniLM-L12-v2 (compared) | **Changed** |
| Vector store | FAISS | FAISS (Flat / IVF / HNSW compared) **+ ChromaDB** | **Extended** with an index study |
| Hybrid retrieval | FAISS + BM25 | FAISS + BM25 + metadata filter | **Adopted and extended** |
| Re-ranking | FlashRank | Cross-encoder (sentence-transformers) | **Changed** |
| Compression | ContextualCompressionRetriever | ContextualCompressionRetriever | **Adopted** |
| Interface | Research pipeline | FastAPI + React chat app showing the evidence | **Added** |
| Evaluation | RAGAS on 339 CTIBench queries | P@k, R@k, MRR on 30 labelled queries; RAG vs LLM-only (1–5 rubric) on 20; index, model and chunking experiments | **Changed** to the course protocol |
| Attribution weakness | Precision 0.091 on attribution | MITRE **procedure chunks** grouped by actor (§9.3) | **Targeted improvement** |

---

## 4. How the plan meets the course requirements

| Guide section | Requirement | Where it is covered |
|---|---|---|
| 3.1 | Real-world problem, reference paper (cited properly), one-page summary, presentation | §2, §3 (presentation already given). The one-page summary is kept at `docs/ragintel_summary.md` (**TODO**: add it); full citation in §24 (**TODO**) |
| 3.2 | Text dataset, at least 5,000 chunks (10,000+ encouraged), metadata, license and terms, no personal data | §7 (about 265,000 chunks; licenses in §7.2) |
| 3.3 | Cleaning, exact and near-duplicate removal, chunking with a justified size and overlap (2 settings encouraged), justified embedding model, persistent storage | §8, §9, §10, §11 |
| 3.4 | FAISS index, deliberate metric, at least 2 index types compared on recall@k, latency, size and build time; parameter tuning; justified final choice | §12 |
| 3.5 | FastAPI/Flask service: query → embed → retrieve → (filter/re-rank) → prompt → LLM; answer only from context; cited chunks with scores; full prompt template in the report | §13, §14 |
| 3.6 | Chat interface; answer with sources and scores; user can change k / index type | §16 |
| 3.7 | 30+ labelled queries; P@k, R@k, MRR; RAG vs LLM-only on 20+ queries (1–5 rubric); comparison with the paper | §17 |
| 4 | Bonus: hybrid search, cross-encoder gain, 2 embedding models, Spark, semantic cache | §18 (all five planned) |
| 5 | Milestones M1–M5 and final report contents | §20, §23 |
| Integrity | Cite all external code, data and models; include **all generative-AI prompts in full** | §23 |

**Grade weighting:** M1–M4 are 15% each; **M5 (web app + demo + report) is 40%.** That is why the frontend is React (the option the guide prefers) and why the report is planned in detail.

---

## 5. System architecture

The system has three layers: build, answer, and evaluate.

```mermaid
flowchart TB
  subgraph BUILD["1 · Build (Jupyter notebook, PC + RTX 4060 Ti, run once)"]
    S[Sources<br/>NIST · OWASP · MITRE · NVD] --> P[Parse]
    P --> C[Clean + deduplicate<br/>hash · MinHash LSH / Spark]
    C --> K[Parent–child chunking<br/>settings A and B]
    K --> E[Embed<br/>bge-small-en-v1.5 · all-MiniLM-L12-v2]
    E --> ST[(Parquet + NumPy)]
    ST --> CH[(ChromaDB<br/>vector database)]
    ST --> FI[(FAISS<br/>Flat · IVF · HNSW)]
    K --> BM[(BM25 index · bm25s)]
    K --> LK[(CVE-ID lookup)]
  end
  subgraph SERVE["2 · Answer (FastAPI + LangChain backend, React frontend; PC or Mac)"]
    UI[React chat UI] --> API[POST /ask]
    API --> SC{Semantic cache hit?}
    SC -- yes --> OUT
    SC -- no --> QE[Embed query]
    QE --> HR[Hybrid retrieve<br/>FAISS + BM25 · filter inside FAISS]
    HR --> PM[Children → parents]
    PM --> RR[Cross-encoder re-rank<br/>on best-child window]
    RR --> CP[Trim to context budget + build prompt]
    CP --> LLM[LLM]
    LLM --> OUT[Answer + cited chunks + scores + timings<br/>shown in the React UI]
  end
  subgraph EVAL["3 · Evaluate (notebook)"]
    R1[Retrieval: P@k · R@k · MRR]
    R2[RAG vs LLM-only: 1–5 rubric]
    R3[Index · model · chunk · re-rank · cache experiments]
  end
  FI --> HR
  BM --> HR
  LK --> HR
  CH -. browsing · filtered-search comparison .-> EVAL
```

**FAISS is the only vector search on the answer path,** as guide §3.5 requires (query → embed → FAISS retrieve). Metadata filters run *inside* FAISS (§13.1), so the index type chosen in the UI always takes effect. ChromaDB is the project's persistent vector database: it stores every child with its vector and metadata, supports browsing and filtered search in the notebook, and is compared against FAISS in §12.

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
   - PyTorch is installed per platform, at the **same version** on both: `requirements-cuda.txt` uses the PyTorch CUDA wheel index on Windows; the Mac uses the plain `torch==X.Y.Z` wheel (MPS built in).
   - **Mac check (do it early):** loading the pip `torch` and `faiss-cpu` wheels in one process can load two copies of the OpenMP library ("OMP: Error #15", hangs or crashes). Test `import torch`, then `import faiss`, then one search inside a FastAPI worker. If it fails, call `faiss.omp_set_num_threads(1)` (also better for single-query latency), set `KMP_DUPLICATE_LIB_OK=TRUE` only as a stopgap, or install faiss from conda-forge.
5. **The corpus is embedded once.** On the Mac, only questions are embedded, in full fp32 precision.
6. **Paths are relative to the project folder,** found automatically. There are no hard-coded `D:\` paths, so the folder can be copied anywhere.
7. **Portability check:** run the 30 test questions on both machines and confirm the top-k chunk IDs match (§17.6).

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
| Orchestration | `langchain` 1.x, `langchain-classic` (older retrievers), `langchain-community` 0.4.2 (pinned: the package was archived in June 2026 but still works), `langchain-huggingface`, `langchain-chroma` |
| Embeddings / ML | `sentence-transformers`, `torch` (CUDA build on the PC, MPS on the Mac), `transformers` |
| Vectors | `faiss-cpu`, `chromadb` |
| Text | `pymupdf` (PDF), `bm25s` (fast BM25 with save/load), `datasketch` (MinHash LSH), `pyspark` (bonus), `pandas`, `pyarrow` |
| LLM clients | One of `langchain-google-genai`, `langchain-groq`, `langchain-ollama`, `langchain-openai` (§15) |
| Backend | `fastapi`, `uvicorn`, `pydantic` |
| Frontend | React (Vite), plain `fetch` to the backend |
| Evaluation | `numpy`, `pandas`, `matplotlib` |

`langchain` 1.x requires Python 3.11 or newer; the project venv is Python 3.11.9.

---

## 7. Datasets

### 7.1 Sources in `D:\cyber_rag_cse488\dataset`

| Source | Folder | Format | Contents (measured) | Used | Not used |
|---|---|---|---|---|---|
| **NIST publications** | `datasets--ethanolivertroy--nist-publications-raw/snapshots/…/` | PDF + `metadata.json` | 254 PDFs (a partial download of the 596-PDF Hugging Face dataset; see the note below the table); 19,999 pages; about 5.9 million words; series: SP 800 (88), SP 1800 (14), IR, CSWP, FIPS, SP 500 | All readable PDFs | 1 duplicate file (SP 800-53r5 stored twice); 2 scanned PDFs with no text layer |
| **OWASP Cheat Sheet Series** | `CheatSheetSeries/cheatsheets/` | Markdown | 144 cheat sheets; about 353,000 words; 1,088 `##` sections; 776 code blocks | `cheatsheets/*.md` | `cheatsheets_draft/`, index pages, `assets/` images |
| **MITRE ATT&CK (STIX 2.1)** | `data/attack-stix-data/` | JSON | Version 20.1. Active objects: Enterprise 26,253, Mobile 2,627, ICS 2,516. About 2,600 knowledge objects (techniques, groups, software, mitigations, campaigns, tactics, data components, assets); 23,000+ relationships with descriptions | `enterprise-attack.json`, `mobile-attack.json`, `ics-attack.json` (latest only) | The 118 numbered older-version files |
| **NVD (JSON 2.0 feeds)** | `nvd/` | JSON | `nvdcve-2.0-2023…2026.json`; 226,274 records, of which 221,070 are not rejected. 769 are in CISA KEV (known exploited). About 92% have a CWE, almost all have a CVSS score. | **All 221,070 non-rejected CVEs** | 5,204 rejected placeholder entries (no vulnerability content) |

**NIST collection note (guide §3.2 asks for the collection method):** the Hugging Face dataset lists 596 PDFs, and 254 of them are on disk. Before M2, either finish the download (the notebook's download step skips files already present), or document which series and years the 254 files cover and why the download stopped, so a grader does not read it as unexplained sampling. **TODO:** decide which.

The earlier Kaggle NVD dataset (`nvd-cve-reports-and-affected-libraries`) was **dropped and deleted**. Its descriptions had been preprocessed for classification (stopwords and key terms removed), which made it unsuitable for retrieval.

### 7.2 Licenses and terms of use

| Source | License / terms | Notes for the report |
|---|---|---|
| NIST | Works of the US government: public domain in the US. The Hugging Face mirror is marked CC0-1.0. | Cite the dataset and the NIST CSRC |
| OWASP Cheat Sheets | Creative Commons Attribution-ShareAlike 4.0 | Attribute OWASP |
| MITRE ATT&CK | ATT&CK Terms of Use (free to use with attribution and copyright notice) | Include the MITRE copyright notice |
| NVD | Public NIST data | Include NIST's notice that the product uses NVD data but is not endorsed or certified by the NVD |

None of the sources contains personal or sensitive personal data.

### 7.3 Metadata kept for each record

`source`, `doc_id`, `title`, `category` (e.g. SP 800, cheat sheet, technique, CVE), `section_path`, `date` (publication or modification date, where available), `url` (or the identifier needed to build one). Source-specific fields are added on top:
- **NIST:** series and publication number
- **OWASP:** file name
- **MITRE:** ATT&CK ID, object type, domain, tactics, platforms
- **NVD:** CVE ID, CVSS score, severity, attack vector, CWE IDs, vendor and product, published date, KEV flag, exploit/patch availability, year

---

## 8. Text processing: parsing, cleaning, deduplication

### 8.1 Parsing (one parser per source → one common document format)

| Source | Parser | Output: one document = |
|---|---|---|
| NIST | PyMuPDF; read the **bookmark tree** (`get_toc`) and the page text | One publication, with its section tree |
| OWASP | Plain file read; headings detected by Markdown `#` levels | One cheat sheet, with its heading tree |
| MITRE | `json` STIX loader; relationship objects linked to their source and target objects | One object card (§9.3) |
| NVD | `json`; only the useful fields kept (§8.3) | One CVE card (§9.4) |

Everything is saved to `data/processed/documents.parquet`.

### 8.2 Cleaning and normalization

| Source | Cleaning steps |
|---|---|
| All | Unicode NFKC normalization; fix broken encodings; collapse whitespace; join words broken across lines by hyphens |
| NIST | Remove page headers and footers (lines repeated on more than 30% of pages; found in 242 of 254 PDFs); remove page numbers, the table of contents, reference and bibliography sections, and blank pages; keep `[Assignment: …]` placeholders |
| OWASP | Turn `[text](url)` into `text`; drop image references and HTML comments; keep code blocks and tables intact |
| MITRE | Remove `(Citation: …)` markers; turn `[name](https://attack.mitre.org/…)` into `name`; remove `<code>` tags but keep their content |
| NVD | Keep the English description only (full text, including Linux kernel descriptions); turn CPE strings into readable "vendor product version"; build a short "Exploit available / Patch available" note from the reference tags |

### 8.3 NVD field selection

| Kept | Dropped |
|---|---|
| CVE ID, English description, published date | Full reference URL lists (dozens per CVE; we keep 1–2 advisory URLs) |
| CVSS base score, severity, attack vector (the newest CVSS version available) | CVSS sub-scores and vector details |
| CWE IDs | `lastModified`, `cveTags`, `evaluatorComment` |
| Affected vendor / product / version (from `configurations`; from `affected` when that is missing) | Raw CPE match strings and the nested configuration logic |
| KEV fields: `cisaVulnerabilityName`, `cisaRequiredAction`, `cisaActionDue` | |
| Exploit / patch availability (from reference tags) | |

**Data profile notes for the report:**
- **Linux kernel CVEs (18,170):** their descriptions are code-change messages.
- **WordPress plugin CVEs (~11,800):** they use template text.
- **No CVSS score yet (6,177):** mostly 2026 records still under analysis.
- **Very short descriptions (5,474):** under 12 words.
- **Decision:** all of these are **kept** and tagged so they can be filtered (`linux-kernel`, `wordpress`, `severity: not yet scored`).

### 8.4 Deduplication (required by the guide, §3.3)

1. **Whole-document exact duplicates:** a SHA-256 hash of the file or its normalized text. This catches, for example, the duplicate SP 800-53r5 PDF.
2. **Chunk-level exact duplicates:** a SHA-256 hash of the normalized chunk text.
3. **Near duplicates:** MinHash (128 permutations, word 5-gram shingles) + LSH with Jaccard similarity ≥ 0.9. This catches NIST boilerplate (disclaimers, "available free of charge" notices) and near-identical CVE descriptions.
   - **Default:** `datasketch`.
   - **Bonus version:** Spark `MinHashLSH` (§18).

**How NVD near-duplicates are handled (decision: keep every CVE):**
- About 15,900 CVE records have text identical to another CVE apart from version numbers. (This counts the extra copies, not the groups.)
- **Every non-rejected CVE stays its own parent and child.** Near-identical CVEs are still *different* vulnerabilities, with their own IDs, products and versions. Merging them would make the CVE lookup return another CVE's text, and the LLM would cite the wrong ID and versions.
- For CVEs, MinHash LSH is run to **measure and report** near-duplicates. Each card gets a `near_dup_group` column, so results can show "N similar CVEs" and the evaluation can treat a group consistently. This meets the guide's deduplication requirement for NVD without deleting real records.
- Exact and near duplicates are **removed** for NIST, OWASP and MITRE text (duplicate files, boilerplate chunks, repeated passages), where a duplicate is truly redundant.

**Report output:** a table of records before and after each stage, per source.

---

## 9. Chunking: the parent–child design

### 9.1 Concept

- **Parent:** a meaningful unit of text: one *section* of a document, or one *card* for a record. This is what the **LLM reads**.
- **Child:** a small piece cut *inside* one parent. This is what **FAISS / ChromaDB searches**.
- **Link:** every child stores the `parent_id` of its parent.

**Only children are embedded.** Parents are stored as plain text in `parents.parquet` and fetched by ID when needed.

**Why two sizes:**
- A small child has one precise topic, so its vector matches questions sharply.
- A large parent gives the LLM enough context to answer properly.
- So we **search small, answer big**.

**Shared rules for all four sources:**
1. Children never cross a parent boundary.
2. Each child's text starts with a **context header** (source > document > section), e.g. `[NIST SP 800-61r3 > 3 Incident Response > 3.2 Detection]`.
3. Parents are capped at about **1,500 tokens**: longer ones are split at paragraph breaks into several parents with the same section path.
   - **NIST and OWASP only:** sections under about **100 tokens** are merged into the next section.
   - **MITRE and NVD cards are never merged.** One card is always one object or one CVE. Cards are only split when they are too long.
4. Overlap is used only *between children of the same parent*, never between different cards or sections.
5. **The chunk size is the total encoder input:** context header + body + 2 special tokens ≤ chunk size ≤ the model's `max_seq_length`.
   - The body budget is computed for each chunk as `size − header_tokens − 2`.
   - Token counts use the embedding model's own tokenizer.
6. **No silent truncation:**
   - Oversized code blocks and tables are split at line boundaries, keeping the header.
   - A build-time assertion checks that the largest child fits the model: ≤ 254 tokens for MiniLM (with `max_seq_length` set to 256) and ≤ 510 for bge-small.
   - The notebook reports how many chunks were at risk.

### 9.2 NIST and OWASP (documents): one rule for every file

| Step | NIST | OWASP |
|---|---|---|
| Find sections | The deepest-level **PDF bookmarks**. Each section runs from its bookmark to the next one. If there are no bookmarks (62 PDFs), detect numbered headings (`3.2.1 …`). If there are no headings either, the whole document is one section. | The deepest Markdown heading level present (`##` or `###`). Each section runs from its heading to the next one. |
| Parent | One section (capped and merged as in §9.1) | One section (capped and merged as in §9.1) |
| Children | Recursive split (paragraph → sentence → word) to the chunk setting's size and overlap | Same; code blocks and tables are kept whole when they fit, otherwise split at line boundaries with the header repeated |

**No special cases.** SP 800-53 goes through the same rule. Its deepest bookmarks happen to be individual controls (AC-1, AC-2, …), so its parents become controls automatically.

### 9.3 MITRE ATT&CK (records): object cards

**Parent = one card per object:**
- techniques and sub-techniques, groups, software (malware and tools), campaigns
- mitigations, tactics, data components, ICS assets

**Skipped:**
- revoked or deprecated objects
- relationship objects themselves (merged into cards)
- detection-strategy objects (their descriptions are empty)
- matrix, identity, collection and marking objects

**Card content:**
1. **Header:** name, ATT&CK ID, type, domain (enterprise / mobile / ICS), tactics, platforms
2. **Description,** cleaned
3. **Relationship summary:** e.g. technique → "Used by: …", "Mitigated by: …"; group → "Software used: …"
4. **Procedure examples, only on group, software and campaign cards:** one line per *uses* relationship, e.g. `T1003 OS Credential Dumping: used Cobalt Strike to carry out credential dumping using ProcDump.`

Keeping procedures on the actor's card means each sentence is stored once. These lines target RAGIntel's weakness on attribution questions ("which group does X?").

**Children:**
- A card that fits in one chunk is its own single child.
- Longer cards are split: description text is cut at sentences, with overlap; the procedure list is cut **between lines, without overlap**, since each line is a complete fact.
- Very long cards (for example, groups with 100+ procedures) are split into several parents (`APT29, part 1/3`).

### 9.4 NVD (records): one CVE card

**Card example:**
```
[NVD] CVE-2024-3094 | CRITICAL 10.0 | Network | CWE-506 | Published 2024-03-29 | Known exploited: no
Affected: tukaani xz 5.6.0, 5.6.1 | Exploit available: yes | Patch available: yes
Malicious code was discovered in the upstream tarballs of xz, starting with version 5.6.0. ...
```

- **Parent = one CVE card. Child = the same card** in about 95% of cases.
- **A card longer than the chunk size** is split into `part 1/n …`. Every part repeats the header line and shares `parent_id = CVE ID`, with overlap only between the parts of that card.
- **When answering,** any matching part brings back the whole card, and the same CVE is never shown twice.

### 9.5 Chunk size and overlap experiment (two settings)

| Setting | Child size | Overlap | Purpose |
|---|---|---|---|
| **A** | 200 tokens | 30 tokens (15%) | Default: about one paragraph, so each vector covers one focused idea |
| **B** | 400 tokens | 60 tokens (15%) | Larger pieces: more context per vector, less precise matching |

- **What changes between them:** both settings use 15% overlap, so only the size changes.
- **Why the overlap is enough:** the overlap is longer than an average sentence (about 25 tokens), so a sentence cut at a boundary appears whole in one of the two neighbouring children.
- **Where the setting applies:** NIST and OWASP children. MITRE and NVD cards are only split when they exceed the size, so they are mostly the same in both settings.
- **Model limit:** `all-MiniLM-L12-v2` ships with `max_seq_length = 128`, and its position limit is 512. We set it to **256** explicitly, and state that in the report.
  - **MiniLM runs on setting A only,** since setting B (400) exceeds 256.
  - **`bge-small-en-v1.5` (512) runs on both settings.**
  - **Check after loading:** the notebook prints `max_seq_length` for each model, so no limit is assumed.
- **Optional third run:** 200 tokens with 0 overlap, to test whether overlap helps at all.

### 9.6 Data schema

`parents.parquet`

| Column | Example |
|---|---|
| `parent_id` | `nist:sp800-61r3:s3.2` · `owasp:password-storage:h2-3` · `mitre:T1059.001` · `nvd:CVE-2024-3094` |
| `source` | `NIST` · `OWASP` · `MITRE` · `NVD` |
| `doc_id`, `title`, `section_path`, `category`, `date`, `url` | |
| `text` | Full parent text |
| `n_tokens` | Token count |
| source-specific columns | §7.3 |

`children_{A,B}.parquet` (row *i* matches row *i* of the embedding file and FAISS vector id *i*)

| Column | Example |
|---|---|
| `child_id` | `nvd:CVE-2026-1234#2` |
| `parent_id` | `nvd:CVE-2026-1234` |
| `part` | `2/2` |
| `text` | Child text with its context header |
| `n_tokens`, `source`, `title`, filter fields (severity, year, ATT&CK type, KEV, `near_dup_group`…) | |

**Row order:** children are **sorted by source** (NIST, OWASP, MITRE, NVD) before embedding. Each source is then one contiguous range of FAISS IDs, which makes source filtering inside FAISS fast (§13.1).

### 9.7 Expected sizes (setting A)

| Source | Children (approx.) | Share |
|---|---|---|
| NVD | ~221,000 | ~83% |
| NIST | ~35,000 | ~13% |
| MITRE | ~6,000 | ~2% |
| OWASP | ~2,500 | ~1% |
| **Total** | **~265,000** | |

Because NVD is about 83% of the corpus, the **source filter** and **BM25 hybrid search** (§13) matter: they stop CVE cards from crowding out NIST, OWASP and MITRE passages.

---

## 10. Embeddings

### 10.1 Models (both are used and compared)

| | `BAAI/bge-small-en-v1.5` | `sentence-transformers/all-MiniLM-L12-v2` |
|---|---|---|
| Parameters | 33M | 33M |
| Embedding dimension | 384 | 384 |
| Max input | 512 tokens | Ships with 128; we set 256 (position limit 512); trained at 128 |
| Trained for | Retrieval (query → passage) | General sentence similarity |
| MTEB retrieval | 51.7 (MTEB v1); 53.9 (MTEB v2) | ≈42 (MTEB v1, approx.) |
| Query prefix | `Represent this sentence for searching relevant passages: ` (queries only) | None |
| License | MIT | Apache-2.0 |
| Role | Main candidate; runs on settings A and B | Proposal baseline; runs on setting A |

**Why these two:**
- **Language:** both are English models, which matches the corpus.
- **Size:** both are small enough to embed about 265,000 chunks quickly and to run on a laptop for the demo.
- **Index size:** both use the same 384 dimensions, so index size and memory are equal and the comparison isolates *model quality*.
- **Benchmark expectation:** bge-small was trained for retrieval and scores about 10 points higher on retrieval benchmarks; the experiment checks whether that holds on our corpus.

The final model for the web app is the one with the better Recall@k / MRR on our 30 labelled questions (§17).

### 10.2 Embedding procedure

1. Load with `sentence-transformers` on the detected device (CUDA on the PC); batch size about 256; fp32 results.
2. `normalize_embeddings=True`, so the inner product equals cosine similarity.
3. Embed child texts only (with their context headers).
4. Outputs:
   - `embeddings_bge_A.npy`, `embeddings_bge_B.npy`, `embeddings_minilm_A.npy`
   - each is float32, shape `[n_children, 384]`, about 0.4 GB for 265,000 children
5. A manifest JSON records the model name, version, setting, row count, and a hash of the children file, so outdated embeddings are detected.
6. In LangChain: `HuggingFaceEmbeddings(model_name=…, encode_kwargs={"normalize_embeddings": True}, query_encode_kwargs={"normalize_embeddings": True, "prompt": "<bge query prefix>"})`. `query_encode_kwargs` *replaces* `encode_kwargs` for queries, so normalization is set in both.

---

## 11. Storage: Parquet, NumPy and ChromaDB

| Store | Holds | Purpose |
|---|---|---|
| `parents.parquet` | Parent text + metadata | What the LLM reads; the docstore for the parent–child retriever |
| `children_{A,B}.parquet` | Child text + metadata + `parent_id` | Row-aligned with the embeddings and FAISS ids |
| `embeddings_*.npy` | Child vectors | Indexes can be rebuilt without re-embedding (guide §3.3) |
| **ChromaDB** (`index/chroma/`) | Children with vectors, text and metadata, one collection per model and setting | The persistent **vector database**: browsing, metadata-filtered search in the notebook (source, severity, year, ATT&CK type, KEV), and an extra row in the index comparison (Chroma uses HNSW internally) |
| FAISS (`index/faiss/`) | Flat, IVF, HNSW indexes per model and setting | **All vector search on the answer path**, and the index study |
| BM25 (`index/bm25/A`, `index/bm25/B`) | One `bm25s` keyword index per chunk setting | Hybrid search |
| CVE lookup (`index/cve_lookup.parquet`) | CVE ID → its own parent_id | Direct lookup when a question names a CVE |

**How ChromaDB is loaded (no second embedding pass):**
1. Create each collection with the `chromadb` client using **cosine** space (`metadata={"hnsw:space": "cosine"}`, or the equivalent `configuration` in Chroma 1.x). Chroma's default is L2.
2. Add the saved `.npy` vectors with `collection.add(ids, embeddings, documents, metadatas)`, in batches no larger than `client.get_max_batch_size()`. `langchain-chroma`'s `add_texts` would re-embed every text, so it is not used for loading.
3. Metadata values must be scalars:
   - list fields are stored as delimited strings, e.g. `cwe: "CWE-79|CWE-80"`, `tactics: "execution|persistence"`
   - flags are booleans, e.g. `kev: true`
4. For querying, wrap the collection with `langchain_chroma.Chroma(client=…, collection_name=…, embedding_function=…)`.
5. Convert Chroma's cosine *distance* to similarity (1 − d) before showing it.

If the Chroma folder ever breaks after a version change, it can be rebuilt from the Parquet and NumPy files in minutes.

---

## 12. FAISS indexing and comparison

### 12.1 Similarity metric

Vectors are L2-normalized, and all indexes use **inner product (`METRIC_INNER_PRODUCT`)**, which then equals **cosine similarity**. Both embedding models are trained with cosine similarity. Normalized inner product and L2 distance rank results identically, but inner product gives scores directly in [-1, 1], which the UI displays.

### 12.2 Index types

| Index | How it works | Parameters to tune |
|---|---|---|
| **IndexFlatIP** | Compares the query with every vector. Exact. **Ground truth** for recall. | none |
| **IndexIVFFlat** | k-means groups vectors into `nlist` clusters; a search checks the `nprobe` nearest clusters. Built with `faiss.index_factory(384, "IVF1024,Flat", faiss.METRIC_INNER_PRODUCT)` so the coarse quantizer also uses inner product | `nlist` ∈ {256, 1024, 4096}; `nprobe` ∈ {1, 2, 4, 8, 16, 32, 64, 128} |
| **IndexHNSWFlat** | A layered graph of nearest neighbours; a search walks the graph. Built with `METRIC_INNER_PRODUCT` | `M` ∈ {16, 32, 48}; `efConstruction` = 200; `efSearch` ∈ {16, 32, 64, 128, 256} |
| *(optional)* IndexIVFPQ | IVF plus product quantization (compressed vectors), e.g. `"IVF1024,PQ48"` | `m` ∈ {48, 96} (must divide 384), `nbits` = 8; add a refine step if recall is too low |
| *(extra row)* ChromaDB | Chroma's built-in HNSW, cosine space | `hnsw:M`, `hnsw:construction_ef` and `hnsw:search_ef` set to match the FAISS HNSW setting compared (Chroma's default `search_ef` of 10 would be unfair); filtered-query recall measured separately |

- **Fixed seed:** IVF training uses a fixed random seed, and the trained index is saved, so results are reproducible and identical on the Mac.
- **Build hardware:** all indexes are built with `faiss-cpu` (portable files).

### 12.3 Measurements

For each index and parameter setting, on each embedding set:

| Metric | How |
|---|---|
| **Recall@10 and Recall@40 vs Flat** | For each sample query, the fraction of the Flat top-k that the index also returns. k = 40 matches the number of children the backend fetches |
| **Query latency** | Mean and p95 time per single query (after warm-up), CPU, same thread count; also batch throughput |
| **Index size / memory** | File size on disk and memory used after loading |
| **Build time** | Training + adding vectors |

**Sample queries (1,000 total):**
- **500 synthetic questions:** generated by the LLM from randomly sampled children, stratified by source. The generation prompt is saved for the report appendix.
- **500 child texts used as queries:** encoded *with* the query prefix. Each searches k + 1 results and drops its own vector, which would otherwise always rank first and inflate recall.
- **Reporting:** recall is reported separately for the two query types.

**Outputs:** a results table (CSV) and a **recall-vs-latency plot** per index family.

### 12.4 Final index choice (written in the report)

**Selection rule:** the fastest configuration with **Recall@40 ≥ 0.95** against Flat (the k the backend actually uses) that fits the Mac's memory comfortably. The decision and its reasons (dataset size of about 265,000 vectors × 384 dimensions, interactive-latency target under about 50 ms for search) go in the report.

**What the web app offers:** all three index types stay available in the settings panel, so the trade-off can be shown live.

---

## 13. RAG backend (FastAPI + LangChain)

### 13.1 Request pipeline (`POST /ask`)

| # | Step | Implementation |
|---|---|---|
| 1 | Receive request | JSON: `question`, `k` (**number of parents passed to the LLM**, default 5), `index_type` (`flat` / `ivf` / `hnsw`), `sources` filter, NVD filters (severity, year, KEV), `use_hybrid`, `use_rerank`, `use_cache`, `use_compression` |
| 2 | Query embedding | Same model as the index; the bge query prefix is added; normalized. **Computed once and reused** by the cache (step 3) and dense retrieval (step 5) |
| 3 | Semantic cache | See §13.3. Uses the vector from step 2 |
| 4 | CVE-ID detection | Regex `re.compile(r"\bCVE-\d{4}-\d{4,}\b", re.I)`, matches upper-cased; the CVE's **own** card is fetched from the lookup table and pinned into the results |
| 5 | Dense retrieval (FAISS) | Search the chosen FAISS index for the top **8k children** (40 for k = 5), with `nprobe` / `efSearch` set on the FAISS object. **Filters run inside FAISS:** children are sorted by source, so a source filter is a `faiss.IDSelectorRange` (or a union of ranges), and NVD severity / year / KEV filters use `faiss.IDSelectorBatch` built from the children Parquet. Selectors are passed through `SearchParameters` (Flat), `SearchParametersIVF` or `SearchParametersHNSW`. The child scores (cosine) are kept |
| 6 | Hybrid (BM25) | `bm25s` index for the active chunk setting → top 8k children with BM25 scores (the same filters applied). Fused with the dense list by our own **weighted reciprocal rank fusion** (constant c = 60, equal weights). Dense score, BM25 score and both ranks are kept per child |
| 7 | Children → parents | Group by `parent_id`; a parent's score is its best child's fused score; remember each parent's **best child**; keep the top **2k parents** for re-ranking (20 in evaluation, §17.2) |
| 8 | Re-rank | Cross-encoder (`cross-encoder/ms-marco-MiniLM-L-6-v2`; `BAAI/bge-reranker-base` as the alternative), via `HuggingFaceCrossEncoder.score(pairs)`. It scores (question, **best-child window**) pairs, a window of about 450 tokens around the best child, because cross-encoders read at most 512 tokens and a whole 1,500-token parent would be cut short. Keep the top **k** parents. The rerank score is kept |
| 9 | Context trimming / compression | Fixed **context budget of about 3,000 tokens** for all passages together. Each parent is trimmed to the window around its best child when needed. Optional compression (`use_compression`) runs `EmbeddingsFilter` on child-sized pieces of each parent (split, filter, rejoin), so the filter never reads a truncated parent |
| 10 | Prompt assembly | Number the sources `[1] … [k]` with source, title, section or ID, date and URL; insert into the template (§14) |
| 11 | Generation | The chat model from the LLM settings (§15), temperature 0 |
| 12 | Citation check | Cited numbers must exist in the context; an answer with no valid citation (and no "not enough information" reply) is flagged in the response |
| 13 | Response | JSON: `answer`, `citations` (the `[n]` numbers used), `chunks` (text, source, title, section, URL, metadata, dense score, BM25 score, fused rank, rerank score), `timings_ms` per step, `cache_hit`, `settings` (including the derived 8k and 2k sizes, shown in the UI's diagnostics) |

### 13.2 LangChain components

**Why LangChain is used selectively here:** LangChain's stock retrievers return documents *without* their scores:
- `MultiVectorRetriever` maps children to parents internally.
- `EnsembleRetriever` and `CrossEncoderReranker` drop the scores.

The guide requires the similarity scores to be returned and shown (§3.5). So the scoring core of `/ask` is written as **custom LangChain `BaseRetriever` classes** that keep every score in the document metadata. Stock LangChain components are used wherever their output is enough.

| Purpose | Component | Package |
|---|---|---|
| Embeddings | `HuggingFaceEmbeddings` (`encode_kwargs` / `query_encode_kwargs`) | `langchain-huggingface` |
| Dense retriever (answer path) | Custom `FaissParentRetriever(BaseRetriever)`: FAISS search with selectors → child scores → parents | `langchain-core` + `faiss` |
| Keyword retriever | Custom `Bm25sRetriever(BaseRetriever)` returning BM25 score and rank | `langchain-core` + `bm25s` |
| Hybrid | Custom weighted-RRF retriever that combines the two and keeps both scores | `langchain-core` |
| Re-ranking | `HuggingFaceCrossEncoder` (`.score()` on best-child windows) | `langchain-community` |
| Compression | `EmbeddingsFilter` on child-sized pieces (optional) | `langchain-classic` |
| Prompt + chain | `ChatPromptTemplate` + LCEL (`prompt | llm | StrOutputParser()`) | `langchain-core` |
| Chat model | `init_chat_model("<provider>:<model>", temperature=0)` | provider package (§15) |
| Vector store wrapper (notebook demos) | `FAISS(embedding_function, index, docstore=InMemoryDocstore(...), index_to_docstore_id, distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT)` (without `MAX_INNER_PRODUCT` the wrapper would treat similarities as L2 distances) | `langchain-community` |
| Vector database | `Chroma` wrapper over the cosine collection (§11) | `langchain-chroma` |
| Teaching demo (notebook) | `MultiVectorRetriever` (`id_key="parent_id"`), `EnsembleRetriever`, `ContextualCompressionRetriever(base_compressor=DocumentCompressorPipeline([CrossEncoderReranker(...), EmbeddingsFilter(...)]))`, to show the stock LangChain pattern next to our scored version | `langchain-classic` |

**Notes:**
- `ParentDocumentRetriever` is not used, because it re-splits documents with its own splitter.
- `LLMChainExtractor` is not used. It would add an LLM call (and a hidden prompt) for each passage.
- LangServe is deprecated, so the API is plain FastAPI (as the guide requires).
- Retrievers are called with `.invoke()`.

### 13.3 Semantic cache design (bonus)

- **Key:** one cache per embedding model, as a FAISS `IndexIDMap(IndexFlatIP)` of past question vectors. Each entry stores the response and its settings key (model, chunk setting, index type, k, filters, switches).
- **Hit rule:**
  - cosine ≥ threshold (0.95 by default), **and** the same settings key, **and**
  - **the same set of identifiers** in both questions: CVE, CWE, ATT&CK T/G/S/M IDs and NIST SP numbers, extracted by regex.
- **Why the identifier rule:** "Explain CVE-2024-3094" and "Explain CVE-2024-3095" embed almost identically (cosine above 0.97), so without it the cache would return the wrong answer.
- **Storage:** in memory, with optional saving to disk; size-limited with the oldest entries evicted first.

### 13.4 Other endpoints

| Endpoint | Returns |
|---|---|
| `GET /config` | Available index types, sources, embedding model, LLM, default settings |
| `GET /parent/{parent_id}` | Full parent text and metadata (for "view full source" in the UI) |
| `GET /health` | Status, loaded indexes, device (CUDA / MPS / CPU) |

### 13.5 Startup

The backend loads, once:
- the parents and children Parquet files
- the chosen FAISS indexes and the ChromaDB client
- the BM25 index and the CVE lookup table
- the embedding model, the cross-encoder, and the LLM client

Device selection follows CUDA → MPS → CPU. Nothing is embedded or trained at startup.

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
   controls, techniques or affected products.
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

**LLM-judge prompt** (optional second scorer for §17.4; the same rubric the human scorers use)
```
You are grading an answer to a cybersecurity question. Use ONLY the gold reference
passages below to decide what is true.

Gold reference passages:
{gold_passages}

Question: {question}
Answer to grade: {answer}

Score each criterion from 1 (very poor) to 5 (excellent):
- correctness: are the answer's claims factually right according to the gold passages?
- support: is every claim supported by the gold passages (no invented facts)?
- relevance: does the answer address the question asked?
If the question is out of scope and the answer says the sources do not contain enough
information, give correctness 5. If the question is in scope and the answer refuses,
give correctness 1.
Return JSON only: {"correctness": n, "support": n, "relevance": n, "reason": "<one sentence>"}
```

**Synthetic question prompt** (index study queries, §12.3)
```
Write one realistic question that a security analyst or student might ask, which the
following passage answers. Do not copy phrases longer than four words from the passage.
Do not mention "the passage". Return only the question.

Passage ({source}):
{child_text}
```

Every prompt above lives in `backend/prompts.py` (or `eval/prompts.py`). That file is the single source, and it is copied into the report word for word.

---

## 15. LLM options

The LLM is chosen in **one settings cell** (notebook) and **one config value** (backend), using `init_chat_model("<provider>:<model>", temperature=0)`, so switching needs no other code changes.

| Option | Free tier (checked Dec 2026; limits change, so confirm in each console) | Package | Notes |
|---|---|---|---|
| **Google Gemini** (AI Studio) | Free Gemini Flash / Flash-Lite models, no credit card; prompts on the free tier may be used for training | `langchain-google-genai` | Recommended first choice; the corpus is public, so the training caveat is acceptable |
| **Groq** | `openai/gpt-oss-120b`, `openai/gpt-oss-20b`; about 100 requests/day, 10/min, 8K tokens/min per model | `langchain-groq` | Very fast. A RAG call uses about 3,500–4,000 tokens (3,000-token context budget + prompt + answer), so 8K tokens/min allows about **2 RAG calls per minute**. Fine for the demo, slow for evaluation |
| **OpenRouter** (`:free` models) | 50 requests/day; 1,000/day after a one-time ~$10 credit purchase | `langchain-openai` (custom `base_url`) | Many free open models |
| Cloudflare Workers AI | 10,000 "neurons"/day (about 300K+ tokens on gpt-oss-20b) | `langchain-openai` (custom `base_url`) | Fallback |
| **Ollama (local)** | Unlimited; `gpt-oss:20b` fits the 16 GB GPU; a smaller model on the Mac | `langchain-ollama` | Offline fallback; no rate limits |
| Not viable as free | GitHub Models (retired July 2026), Mistral (no free API), Hugging Face (no free credits), Cerebras (30-day trial) | | |

**Evaluation budget:**
- **Calls:** at least 20 in-scope questions + the out-of-scope set, × 2 conditions, is about 50–60 generation calls (about 110 with an LLM judge). The 500 synthetic index-study questions (§12.3) are generated once and cached on disk.
- **Provider:** prefer **Gemini's free tier or local Ollama** for evaluation runs; Groq's per-minute token limit makes it slow for this.
- **Setup:** every generation is cached to disk, so a re-run never spends calls twice. Both conditions use **the same model at temperature 0**.

---

## 16. Web frontend (React)

**Stack:** React (Vite) single-page app that calls the FastAPI backend (CORS enabled).

| Panel | Contents |
|---|---|
| **Chat** | Question box; conversation history; the answer shown with clickable `[1]` `[2]` citations that highlight the matching source card |
| **Sources** | One card per cited chunk: source badge (NIST / OWASP / MITRE / NVD), title, section or ATT&CK ID or CVE ID, date, URL link, similarity score, rerank score, metadata (e.g. CVSS severity, KEV flag), the retrieved text, and "view full source" (calls `/parent/{id}`) |
| **Settings** | `k` slider (number of sources given to the LLM); index type (Flat / IVF / HNSW) with its `nprobe` / `efSearch`; source filter checkboxes; switches for hybrid search, re-ranking, compression and cache; for NVD, severity / year / KEV filters |
| **Diagnostics** | Time per step (embed, retrieve, rerank, LLM, total); the derived sizes (children fetched, parents re-ranked); cache hit/miss; device in use; shows the index trade-offs live during the demo |
| **Messages** | "Not enough information in the sources" shown distinctly; a friendly message if the backend or LLM is unreachable |

---

## 17. Evaluation plan

### 17.1 Labelled query set (at least 30; planned 40)

**What a test item is:** a question **plus its answer key**: the parent ID(s) that contain the answer, and a short gold answer.

```json
{"id": "owasp-01", "source": "OWASP", "question": "...", "relevant_parents": ["owasp:password-storage:argon2id"],
 "section_path": ["Password Storage Cheat Sheet", "Password Hashing Algorithms", "Argon2id"],
 "gold_answer": "...", "evidence": "<verbatim excerpt from the section>", "origin": "hand-written"}
```

**Where the questions come from (checked December 2026):**

| Source | Existing dataset | What one item gives | Our work | Questions |
|---|---|---|---|---|
| **MITRE ATT&CK** | **AttackQA** (`sambanovasystems/attackqa`, 25,335 Q&A, Apache-2.0) and **CTIBench CTI-MCQ** (`AI4Sec/cti-bench`, ~2,500 multiple-choice questions, CC BY-NC-SA 4.0) | A question, an answer, and the ATT&CK ID it comes from (AttackQA `subject_id`; CTI-MCQ attack.mitre.org URL) | Check every ID still exists (not revoked) in v20.1; drop detection questions ("How can X detect Y?"), because ATT&CK reworked detections in v18; add 2 attribution questions ("Which groups use T1059.001?") | 10 (8 AttackQA + 2 attribution) |
| **NVD** | **CTIBench CTI-RCM** (1,000 CVEs → CWE) and **CTI-VSP** (1,000 CVEs → CVSS vector), sampled from 2024 CVEs; **AthenaBench Mini** (200 + 200 items from 2025 CVEs; academic non-commercial licence) | A CVE description, the exact answer (CWE or CVSS vector) and the CVE ID | Keep only CVE IDs present in our snapshot; reword into natural questions: **half name the CVE ID**, **half describe the flaw without the ID** (so search is tested, not just ID lookup) | 10 |
| **NIST** | **`ethanolivertroy/nist-cybersecurity-training`** (auto-generated Q&A from the same NIST collection, CC0) | A question, an answer copied from the PDF, and the **document name** only | Keep items whose document is among our 254 PDFs; **find and mark the exact section**; **reword** the question so it does not copy the PDF | 10 |
| **OWASP** | **None:** no dataset is built from the Cheat Sheet Series (SecEval and others are general multiple-choice sets with no link to cheat sheets) | — | **Hand-written** questions with gold answers taken from the section text. A first set of 12 (10 to use, 2 spares) is in `eval/owasp_queries.jsonl` and **Appendix A** | 10 |

**Labels:**
- **Relevance is judged at parent level,** so results do not depend on the chunk setting.
  - **NIST/OWASP:** a section is identified by its section path, so a parent that was split under the 1,500-token cap counts as one unit. The `section_path` is turned into the final `parent_id` once chunking exists.
  - **NVD product questions** keep the relevant set bounded (e.g. "known-exploited Apache Struts CVEs" or one version range), so Recall@10 is not capped by dozens of relevant CVEs.
- **Labelling method:**
  1. **Draft:** take benchmark items, or for NIST and OWASP write (or have an LLM draft) a question from one section, so its source section is known. Save any LLM prompt for the report appendix.
  2. **Human review:** edit the wording so it doesn't copy the source text; drop weak questions.
  3. **Pooling:** run every retrieval configuration, take the union of the top 20 results, and have **two team members** mark every other parent that also answers the question.
  4. **Resolve disagreements** together and report the agreement (Cohen's κ).
- **Storage:** `eval/queries.jsonl` (all sources), built from `eval/owasp_queries.jsonl` and the per-source files.
- **Licences:** CTIBench and SecEval are CC BY-NC-SA 4.0, AthenaBench is academic non-commercial with attribution, AttackQA is Apache-2.0, the NIST set is CC0. All are fine for coursework and are cited in §24.

**Reference-paper subset:** add 10–20 **CTIBench** items (CTI-ATE and CTI-MCQ, from the benchmark RAGIntel used; the guide allows reusing the paper's benchmark queries). This gives at least one directly comparable number (§17.7).

**Answer-quality set (§17.4):** 5 questions per source are taken from the 40 (each already has a gold answer). For NVD, the **2025 CVEs from AthenaBench** are likely newer than the LLM's training data, so they test where RAG should clearly beat the LLM alone. Their CWE and CVSS answers can also be scored automatically: CWE exact match, and the CVSS base-score difference.

### 17.2 Retrieval metrics

**Ranked list:** every configuration produces a ranked list of the top **20 parents**. With re-ranking, all 20 are re-ordered (the app keeps only k for the LLM). So k up to 10 is valid for every configuration.

For k ∈ {1, 3, 5, 10}:
- **Precision@k:** relevant retrieved in the top k, divided by k
- **Recall@k:** relevant retrieved in the top k, divided by all relevant
- **MRR@10:** mean of 1 / rank of the first relevant result within the top 10; 0 if none is found
- **R-precision:** precision at rank |relevant|, which is robust when relevant-set sizes differ
- **Context precision:** the share of the k passages sent to the LLM that are relevant. This is a RAGAS-style figure that can sit next to RAGIntel's context precision

**Statistics:** with about 30 questions, differences between configurations are reported with **paired bootstrap 95% confidence intervals** (or a Wilcoxon signed-rank test), not means alone.

### 17.3 Retrieval experiments

| Experiment | Compares | Shows |
|---|---|---|
| E1 Chunk setting | bge-small: setting A (200/30) vs B (400/60) | Justifies chunk size and overlap (guide §3.3) |
| E2 Embedding model (bonus) | bge-small vs MiniLM-L12 on setting A | Picks the final model |
| E3 Re-ranking (bonus) | Best config with vs without cross-encoder | P@k improvement from re-ranking |
| E4 Hybrid (bonus) | Dense only vs dense + BM25 vs + metadata filter | Value of keyword search (CVE / technique IDs) |
| E5 Index type | Flat vs IVF vs HNSW (final params) on the labelled queries | Whether approximate search changes end-to-end quality |
| E6 Compression | With vs without `EmbeddingsFilter` (on child-sized pieces) | Context length saved vs answer quality |
| E7 Vector engine | FAISS HNSW vs ChromaDB HNSW (matched parameters), unfiltered and filtered | What the vector database adds, and its cost |

### 17.4 Answer quality: RAG vs LLM-only

- **Questions:**
  - **At least 20 in-scope questions** (a subset of §17.1), each scored on all three criteria.
  - **A separate set of about 5–10 out-of-scope questions** to test the "not enough information" behaviour. These are reported on their own and are **not** counted toward the 20.
- **Systems:** (a) full RAG pipeline; (b) LLM-only baseline prompt (§14). Same model, temperature 0.
- **Rubric (1–5 each; both systems judged the same way, against the same gold parents):**
  - **Correctness:** is the answer factually right?
  - **Groundedness (support by gold sources):** is every claim supported by the question's gold passages? Using the same reference for both systems keeps the comparison fair.
  - **Relevance:** does it answer the question asked?
- **RAG only:**
  - **Citation faithfulness:** do the cited passages actually support the sentences that cite them? Reported separately.
- **Abstention scoring:**
  - out of scope + correct "not enough information" reply → correctness 5
  - in scope + refusal → correctness 1
  - abstention precision and recall are reported for the out-of-scope set
- **Scorers:** two team members score independently (agreement reported, e.g. Cohen's κ). An LLM judge with the same rubric (§14) can be added for comparison.
- **Report:** mean ± standard deviation per criterion and per system, paired confidence intervals, plus examples of wins, losses and hallucinations.

### 17.5 Semantic cache benchmark (bonus)

- **Workload:** 50 questions, including 20 paraphrases of earlier questions and **10 identifier swaps** (the same wording with a different CVE or ATT&CK ID), so the false-hit rate is really tested.
- **Report:** hit rate, false-hit rate (a cached answer for a question that is actually different), and mean latency with and without the cache, at similarity thresholds 0.90 / 0.95 / 0.98, with and without the identifier rule (§13.3).

### 17.6 PC vs Mac consistency

- **What we run:** the 30 labelled questions on the PC and the Mac, with the same index files and settings.
- **What we report:** the share of questions with identical top-k chunk IDs, and the largest score difference.
- **What we expect:** identical rankings. Tiny floating-point differences can only swap near-tied results.

### 17.7 Comparison with RAGIntel

**Directly comparable numbers:**
- **Context precision** (§17.2) on the CTIBench subset, next to RAGIntel's figures (e.g. their 0.091 on attribution queries and 0.790 on CTI-ATE).

We discuss:
- the differences in corpus, metrics and retrieval design
- whether our procedure chunks improve attribution-type questions
- RAGIntel's finding that grounding does not guarantee factual correctness, against our groundedness scores
- the failure cases we observed (e.g. vague questions, NVD crowding results, multi-hop questions)

---

## 18. Bonus items

| Bonus (guide §4) | Our implementation | Measured by |
|---|---|---|
| Hybrid search (BM25 or metadata filter + vectors) | `bm25s` + FAISS fused by weighted RRF; metadata filters (source, severity, year, KEV) inside FAISS through ID selectors, and in ChromaDB | E4 |
| Cross-encoder re-ranker with P@k gain | Cross-encoder on best-child windows of the top 20 parents → top k | E3 |
| Comparison of two embedding models | bge-small-en-v1.5 vs all-MiniLM-L12-v2 | E2 |
| Apache Spark | Spark `MinHashLSH` with `approxSimilarityJoin(df, df, 0.1)` (Jaccard *distance* 0.1 = similarity 0.9) for near-duplicate detection; optionally a `pandas_udf` for text cleaning | Jaccard overlap of Spark's and `datasketch`'s pair sets (they use different hash functions, so they are not identical), plus run time |
| Semantic caching layer | FAISS index of past question embeddings per model, with the identifier rule (§13.3) | §17.5 |

---

## 19. Project folder structure

```
D:\cyber_rag_cse488\
├── .venv\                          Python 3.11 environment
├── dataset\                        raw data (read-only)
│   ├── datasets--ethanolivertroy--nist-publications-raw\   NIST PDFs
│   ├── CheatSheetSeries\           OWASP (cheatsheets\*.md)
│   ├── data\attack-stix-data\      MITRE ATT&CK STIX (latest files)
│   └── nvd\                        NVD JSON 2.0 (2023–2026)
├── data\processed\                 documents / parents / children Parquet
├── models\                         Hugging Face cache (HF_HOME)
├── index\
│   ├── embeddings\                 *.npy + manifest.json
│   ├── faiss\                      flat / ivf / hnsw per model and setting
│   ├── chroma\                     ChromaDB persistent folder
│   ├── bm25\A\, bm25\B\              bm25s index per chunk setting
│   └── cve_lookup.parquet
├── eval\                           queries.jsonl, labels, results CSV, plots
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
├── requirements.txt                shared pinned versions (PC and Mac)
├── requirements-cuda.txt           PyTorch CUDA build for the Windows PC
└── .env                            API keys (never committed or shared)
```

**Notebook 01, cell plan (every step skips itself when its output exists):**
- **§0 Setup:** paths, Colab detection, package check, hardware detection, automatic garbage collection, settings, LLM settings cell
- **§1 Parse:** the four sources → `documents.parquet`
- **§2 Clean + deduplicate:** report table
- **§3 Chunk:** parents, children A and B, checks and histograms
- **§4 Embed:** bge A and B, MiniLM A
- **§5 Store:** ChromaDB collections (cosine, pre-computed vectors), bm25s indexes, CVE lookup
- **§6 FAISS:** build, sweep, measure, plots, final choice

---

## 20. Timeline and milestones

| Week | Work (from the presentation roadmap) | Milestone and deliverable | Due date |
|---|---|---|---|
| W1 | Sources collected and documented | **M1:** problem statement, paper presentation and one-page summary, dataset and collection report | **TODO** (from instructor) |
| W2 | Parsing and cleaning | | |
| W3 | Deduplication and chunking (settings A and B) | | |
| W4 | Embeddings (2 models), ChromaDB | **M2:** text pipeline (cleaning, deduplication, chunking, embedding) | **TODO** |
| W5 | FAISS indexes, parameter sweeps | **M3:** index build and comparative evaluation report | **TODO** |
| W6 | FastAPI RAG backend, hybrid, re-ranking, compression, cache | | |
| W7 | Labelled queries, retrieval evaluation, RAG vs LLM-only, React frontend | **M4:** RAG backend and retrieval evaluation (P@k, R@k, MRR) | **TODO** |
| W8 | Demo preparation (Mac), final report | **M5:** web app, final demo, project report | **TODO** |

Fill in the instructor's real deadlines. If the remaining time is shorter than eight weeks, W2–W4 and W6–W7 can be run in parallel by different team members (§20.1).

### 20.1 Team responsibilities

The guide requires each member's contribution in the final report. Assign an owner per stage now, and keep a short per-member log in `docs/contributions.md` from week 1.

| Area | Owner | Support |
|---|---|---|
| Data collection, parsing, cleaning, deduplication (incl. Spark) | **TODO** | |
| Chunking, embeddings, ChromaDB | **TODO** | |
| FAISS index study and report | **TODO** | |
| FastAPI backend, retrieval, re-ranking, cache, prompts | **TODO** | |
| React frontend and demo | **TODO** | |
| Labelled queries, evaluation, comparison with RAGIntel | **TODO** (two members label and score) | |
| Final report editing and AI prompt appendix | **TODO** | |

---

## 21. Risks and mitigations

| Risk | Mitigation |
|---|---|
| NVD (83%) crowds out other sources | Source filter in the UI and API; BM25 hybrid; per-source result diversity check in the evaluation |
| Free-tier LLM rate limits during evaluation | Throttle calls; cache generations to disk; use Ollama locally as a fallback; same model for both conditions |
| `langchain-community` is archived | Pin version 0.4.2; the components we use from it (FAISS wrapper, PyMuPDF loader, cross-encoder) are stable |
| BM25 too slow or memory-heavy at 265,000 documents | Use `bm25s` (sparse matrices, millisecond queries, save/load) instead of `rank_bm25`; one index per chunk setting |
| `torch` + `faiss-cpu` OpenMP conflict on the Mac | Test early (§6.2); `faiss.omp_set_num_threads(1)`; conda-forge faiss as a fallback |
| Cross-encoder reads at most 512 tokens | Re-rank best-child windows, not whole parents (§13.1) |
| Losing AI prompts needed for the appendix | Keep `docs/ai_prompts/` up to date after every session, not only at the end |
| FAISS GPU builds are not available on Windows | Embed on the GPU with sentence-transformers; build indexes with `faiss-cpu` (fast enough at this size, and portable) |
| Mac memory with several indexes loaded | Load only the chosen embedding set's indexes; ~0.4 GB per Flat/HNSW index at 384 dimensions |
| PDF extraction errors (tables, two-column layouts) | Bookmark-based sectioning; header/footer removal; spot-check samples; drop the 2 scanned PDFs |
| Spark setup on Windows (Java, winutils) | Keep `datasketch` as the default; Spark is an optional bonus run |
| Different results on PC and Mac | Same files, versions and settings; fp32 queries; consistency check in §17.6 |
| Hallucinated or uncited answers | Strict prompt; citation check in the backend (cited numbers must exist); "not enough information" path |

---

## 22. Open decisions

| Decision | Options | Status |
|---|---|---|
| LLM provider and model | Gemini free tier / Groq / OpenRouter / Ollama | Open (one-line change, §15) |
| Final embedding model for the app | bge-small-en-v1.5 vs all-MiniLM-L12-v2 | Decided by experiment E2 |
| Final chunk setting | A (200/30) vs B (400/60) | Decided by experiment E1 |
| Final default index | Flat / IVF / HNSW | Decided by §12.4 |
| Add IVF+PQ | Optional fourth index type | Optional |
| Cross-encoder model | ms-marco-MiniLM-L-6-v2 (fast) vs bge-reranker-base (stronger) | Default ms-marco; compare if time allows |
| NIST download | Finish all 596 PDFs, or document the 254 on disk | Open (§7.1) |
| Team responsibilities and deadlines | Fill in §20 and §20.1 | Open |
| Reference paper citation and one-page summary | Add to §24 and `docs/ragintel_summary.md` | Open |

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
  - the RAG, baseline, judge and synthetic-question prompts (§14)
  - **every generative-AI prompt used to develop the tool, in full**, including all chats with AI assistants (such as Claude) for planning, design and code, and the prompts behind this plan document and any automated agent workflows
  - **Start the log now:** save each session's full prompts in `docs/ai_prompts/` (one file per session and member), with a short note on what was generated and how the team checked it. Do not wait until the end: transcripts can be lost or cut short. Prompts must not be summarized or excerpted.
- [ ] Contribution of each team member (from the responsibility table in §20.1 and `docs/contributions.md`)
- [ ] References (papers, datasets, models, libraries, reused code)

---

## 24. References

1. RAGIntel: *LLM-Powered Threat Intelligence: A Retrieval-Augmented Generation Approach for Cyber Attack Investigation*. **TODO:** full citation (authors, venue or arXiv ID, year, URL), copied from the paper.
2. NIST Computer Security Resource Center publications; Hugging Face dataset `ethanolivertroy/nist-publications-raw`.
3. OWASP Cheat Sheet Series, https://cheatsheetseries.owasp.org (CC BY-SA 4.0).
4. MITRE ATT&CK, STIX 2.1 data, https://github.com/mitre-attack/attack-stix-data (version 20.1).
5. NIST National Vulnerability Database, JSON 2.0 data feeds, https://nvd.nist.gov/vuln/data-feeds.
6. BAAI `bge-small-en-v1.5`, https://huggingface.co/BAAI/bge-small-en-v1.5.
7. `sentence-transformers/all-MiniLM-L12-v2`, https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2.
8. FAISS, https://github.com/facebookresearch/faiss.
9. ChromaDB, https://www.trychroma.com.
10. LangChain, https://docs.langchain.com.
11. CTIBench (benchmark used by RAGIntel; a subset of its queries is reused in §17.1), arXiv:2406.07599, https://huggingface.co/datasets/AI4Sec/cti-bench (CC BY-NC-SA 4.0).
12. CISA Known Exploited Vulnerabilities catalog (KEV fields in NVD records).
13. `bm25s`, https://github.com/xhluca/bm25s.
14. Cross-encoder `cross-encoder/ms-marco-MiniLM-L-6-v2`, https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2.
15. AttackQA, https://huggingface.co/datasets/sambanovasystems/attackqa (Apache-2.0).
16. AthenaBench, arXiv:2511.01144, https://github.com/Athena-Software-Group/athenabench (Athena Security Group academic non-commercial licence).
17. NIST cybersecurity training dataset, https://huggingface.co/datasets/ethanolivertroy/nist-cybersecurity-training (CC0-1.0).

---

## Appendix A. OWASP test questions (first set)

No existing dataset covers the OWASP Cheat Sheets, so these questions were written from the cheat sheet text.
They were drafted with AI assistance (prompts to be saved in `docs/ai_prompts/`). Each one was then checked against its file: the heading path exists, the evidence is a word-for-word quote from that section, and the gold answer is fully supported by it.
**The team must still review them** (wording, difficulty) before use. Items 01–10 are the main set; 11–12 are spares. The full records, including the evidence quotes, are in `eval/owasp_queries.jsonl`.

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
| owasp-11 (spare) | My Java class has to be Serializable only because its parent class is, but I never want it rebuilt from incoming bytes. How can I block that? | Deserialization Cheat Sheet > Prevent Deserialization of Domain Objects | Declare a readObject() method with a final modifier in the class that always throws an exception (for example, an IOException saying it cannot be deserialized). Any attempt to deserialize the object then fails. |
| owasp-12 (spare) | If I set CSP with an HTML meta element instead of an HTTP response header, which protections do I lose compared to the header? | Content Security Policy Cheat Sheet > 3. Content-Security-Policy Meta Tag (+2 more relevant sections) | Most features, including full XSS defenses, still work with the meta tag. But you cannot use framing protections (frame-ancestors), sandboxing, or a CSP violation logging endpoint (report-to). |

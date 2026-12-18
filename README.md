# CyberRAG

A cybersecurity assistant that answers from 25,620 passages of NIST publications, OWASP cheat sheets and
MITRE ATT&CK. Every answer cites its passages, and the app says so when they do not hold the answer.

CSE488 Big Data Analytics, East West University, Fall 2026.

| Folder | What it holds |
|---|---|
| `notebooks/` | 01 builds the data and indexes, 02 evaluates them |
| `backend/` | The FastAPI service: search, re-ranking, prompt, LLM, citation check |
| `frontend/` | The React app. `frontend/dist/` is the finished build that the backend serves |
| `data/`, `index/`, `models/` | Passages, search indexes and the two small models. Made by the notebooks; the app only reads them |

## Windows

You need Python 3.11 and [LM Studio](https://lmstudio.ai). [Node.js](https://nodejs.org) 22.12 or newer is needed only to
build the web page: after changing it, or when `frontend/dist` is missing.

**First time**

1. The large files are not in Git. If you cloned the repository, copy `data/processed`, `index`, `models` and
   `frontend/dist` from the build PC into the project folder, or run notebook 01 and then 02 to make the first three.
2. In the project folder, create the Python environment. Skip this if `.venv` already exists.

   ```powershell
   py -3.11 -m venv .venv
   .venv\Scripts\python.exe -m pip install -r requirements-cuda.txt
   .venv\Scripts\python.exe -m pip install -r backend\requirements.txt
   ```

   Without an NVIDIA card, use `.venv\Scripts\python.exe -m pip install torch==2.14.1` in place of the second line.
3. In LM Studio, download `google/gemma-4-e4b` and `qwen3.5-4b` (it may be listed as `qwen/qwen3.5-4b`).

**Every time**

1. In LM Studio, open the Developer tab and start the server.
2. Start the app:

   ```powershell
   powershell -ExecutionPolicy Bypass -File run.ps1
   ```

The page opens at http://127.0.0.1:8000. Press Ctrl+C in the window to stop.

## Mac (Apple Silicon)

You need macOS 15 or newer (for `faiss-cpu` 1.16.1). Python is installed by the setup itself.

**First time**

1. Get the code: `git clone https://github.com/mishkat2025/cyber_rag_cse488.git`. If macOS asks to install the command line
   developer tools, click Install, wait until it finishes, then run the command again.
2. Put `cyberrag_mac_files.zip` (the data, indexes, models and built page; 449 MB, made on the build PC) into the
   project folder or into Downloads. If Safari unpacked it into a `cyberrag_mac_files` folder, that works too. Copy `.env` (the API keys) into the project folder by hand, never through Git.
3. Double-click **`setup_mac.command`**. It installs Python 3.11 and every package into `.venv` (about 1 GB, no admin
   password), unpacks the zip and checks the files. If macOS blocks it, open System Settings, Privacy & Security, and click
   Open Anyway; or run `bash setup_mac.command` in Terminal.
4. In LM Studio, download `google/gemma-4-e4b` and `qwen3.5-4b` (it may be listed as `qwen/qwen3.5-4b`).

**Every time**

1. In LM Studio, open the Developer tab and start the server.
2. Double-click **`start_mac.command`** (or run `bash run.sh`). The page opens at http://127.0.0.1:8000.

The app uses the Apple GPU by itself. If it stops with "OMP: Error #15", start it with
`KMP_DUPLICATE_LIB_OK=TRUE bash run.sh`.

## Models and settings

Choose the model in the app. Local models need nothing else. Online ones need a key in a file named `.env` in the
project folder (never share this file):

```
GOOGLE_API_KEY=your-key
GROQ_API_KEY=your-key
```

These lines are optional, in the same file:

| Line | Meaning |
|---|---|
| `LLM_PROVIDER=lmstudio` | Default provider: `lmstudio`, `gemini`, `groq` or `openrouter` |
| `LLM_MODEL=qwen3.5-4b` | Default model of that provider |
| `LMSTUDIO_BASE_URL=http://127.0.0.1:1234/v1` | Address of LM Studio |
| `CYBER_RAG_SET=bge_B` | Passage set. Only `bge_B` (400-token pieces) has app indexes; `bge_A` was dropped in the evaluation |
| `CYBER_RAG_DEVICE=cpu` | Force a device. Left out: CUDA, then Apple MPS, then CPU |

All other settings are in `backend/config.py`. The prompts are in `backend/prompts.py`.

## Online (Vercel page, backend on this PC)

The page is on Vercel. It forwards its calls (`/ask`, `/config`, `/health`, `/parent/...`) to this PC through an
ngrok tunnel; the address is in `frontend/vercel.json`. The site works only while these run on the PC:

1. LM Studio's server (Developer tab, Start Server).
2. The backend, from the project folder, on port 8001:

   ```powershell
   $env:CYBER_RAG_LLMS = "lmstudio:google/gemma-4-e4b,lmstudio:qwen3.5-4b,groq:openai/gpt-oss-20b,gemini:gemini-3.5-flash-lite"; $env:CYBER_RAG_DAILY_LIMIT = "100"
   .venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8001
   ```

   `CYBER_RAG_LLMS` is the list of models offered: remove Groq and Gemini to keep visitors off your API keys.
   `CYBER_RAG_DAILY_LIMIT` is the most questions per day for everyone together.
3. The tunnel: `ngrok http 8001` (the free plan always gets the same address).

After changing the page, publish it again from `frontend`: `npx vercel --prod`. ngrok's free plan allows 20,000
requests a month, and every open page checks the backend every 30 seconds, so close it when you are done.

`deploy/` holds a Docker setup for a Hugging Face Space (`deploy/stage_space.py` copies the files it needs). Docker
Spaces need Hugging Face PRO.

## When something goes wrong

| Message | What to do |
|---|---|
| "LM Studio's server does not answer" | Start the server in LM Studio's Developer tab |
| "The model … is not downloaded" | Download it in LM Studio |
| "The backend does not answer" | Start the app again and wait for "Ready" |
| "Port 8000 is already in use" | The app is already running, or add `-Port 8001` (Windows) or `--port 8001` (Mac) to the start command |
| "Missing for set bge_B: …" | That file was not copied. Copy it from the PC |

## For development

Run the tests (about one minute; they do not use the LLM):

```powershell
.venv\Scripts\python.exe -m unittest discover -s backend/tests -t .
```

**Change the web page** with live reload: start the app, then run this and open http://localhost:5173.

```powershell
npm --prefix frontend install
npm --prefix frontend run dev
```

Build the page again after a change, then start the app:

```powershell
powershell -ExecutionPolicy Bypass -File run.ps1 -Build
```

On the Mac: `bash run.sh --build`.

API documentation: http://127.0.0.1:8000/docs

## Sources and licences

- **MITRE ATT&CK:** © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.
- **OWASP Cheat Sheet Series:** CC BY-SA 4.0.
- **NIST publications:** works of the US government, public domain in the US.
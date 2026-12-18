"""Builds deploy/out/space: everything the Hugging Face Space needs, as COPIES. Nothing is moved or changed.

    python deploy/stage_space.py --data D:/cyber_rag_cse488

--data is the folder that holds data/, index/ and models/ (they are not in Git). Build the web page first:
npm --prefix frontend run build
"""
import argparse
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
OUT = HERE / "out" / "space"
SET = "bge_B"
MODELS = ["models--BAAI--bge-small-en-v1.5", "models--cross-encoder--ms-marco-MiniLM-L-6-v2"]


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "tests", ".no_exist"))
    else:
        shutil.copy2(src, dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, type=Path, help="folder with data/, index/ and models/")
    data = ap.parse_args().data.resolve()
    if not (REPO / "frontend" / "dist" / "index.html").exists():
        raise SystemExit("Build the web page first: npm --prefix frontend run build")
    if OUT.exists():
        shutil.rmtree(OUT)                                  # only our own output folder

    files = [(REPO / "backend", "backend"), (REPO / "frontend" / "dist", "frontend/dist")]
    files += [(HERE / "space" / n, n) for n in ("Dockerfile", "requirements.txt", "README.md")]
    files += [(data / "data/processed" / n, f"data/processed/{n}") for n in ("parents.parquet", f"children_{SET[-1]}.parquet")]
    files += [(data / "index/embeddings" / n, f"index/embeddings/{n}") for n in (f"embeddings_{SET}.npy", "manifest.json")]
    files += [(data / f"index/faiss/flat_{SET}.faiss", f"index/faiss/flat_{SET}.faiss")]
    # only the index files the app's settings name (config.INDEX_CHOICES), with their .json
    names = re.findall(r'IndexChoice\("final", "([^"]+)"', (REPO / "backend/config.py").read_text(encoding="utf-8"))
    files += [(data / f"index/faiss/final/{n}_{SET}{ext}", f"index/faiss/final/{n}_{SET}{ext}")
              for n in dict.fromkeys(names) for ext in (".faiss", ".json")]
    files += [(data / f"index/bm25/{SET}", f"index/bm25/{SET}")]
    files += [(data / "models/hub" / m, f"models/hub/{m}") for m in MODELS]
    missing = [str(src) for src, _ in files if not src.exists()]
    if missing:
        raise SystemExit("Missing:\n  " + "\n  ".join(missing))
    for src, rel in files:
        copy(src, OUT / rel)

    sizes = sorted(((f.stat().st_size, f.relative_to(OUT)) for f in OUT.rglob("*") if f.is_file()), reverse=True)
    print(f"Staged {len(sizes)} files, {sum(s for s, _ in sizes) / 1e6:.0f} MB, in {OUT}")
    for s, f in sizes[:8]:
        print(f"  {s / 1e6:7.1f} MB  {f}")


if __name__ == "__main__":
    main()

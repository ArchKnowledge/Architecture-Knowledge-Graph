"""Optional search by meaning: finds objects that say the same thing in other words.

    pip install -r 00-system/validation/requirements-embeddings.txt
    python 00-system/validation/embeddings.py     # downloads the model once (23 MB); nothing is sent anywhere afterwards

Search uses it only when the packages and the model are there. Everything runs on this computer, and the model
sends nothing anywhere. It is all-MiniLM-L6-v2 (Apache 2.0) in a fixed version, and is refused when its checksum differs.
"""
from __future__ import annotations

import functools
import hashlib
import importlib.util
import os
import sys
import urllib.request
from pathlib import Path

FOLDER = Path(os.environ.get("DAKB_MODEL") or Path.home() / ".cache" / "archknowledge" / "all-MiniLM-L6-v2")
SOURCE = "https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/resolve/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/"
FILES = {"model.onnx": ("onnx/model_qint8_avx512.onnx", "4278337fd0ff3c68bfb6291042cad8ab363e1d9fbc43dcb499fe91c871902474"),
         "tokenizer.json": ("tokenizer.json", "be50c3628f2bf5bb5e3a7f17b1f74611b2561a3a27eeab05e5aa30f411572037")}
MAX_TOKENS = 256  # the model was made for texts up to this length
BODY_START = 1500  # characters of the text that count; more would be cut off by MAX_TOKENS anyway


def ready() -> bool:
    return all((FOLDER / f).is_file() for f in FILES) and all(importlib.util.find_spec(p) for p in ("numpy", "onnxruntime", "tokenizers"))


@functools.lru_cache(maxsize=1)
def model():
    import onnxruntime
    from tokenizers import Tokenizer
    tokenizer = Tokenizer.from_file(str(FOLDER / "tokenizer.json"))
    tokenizer.enable_truncation(MAX_TOKENS)
    tokenizer.enable_padding()
    return tokenizer, onnxruntime.InferenceSession(str(FOLDER / "model.onnx"), providers=["CPUExecutionProvider"])


def vectors(texts: list[str]):
    """One vector of length 1 per text; the more two texts mean the same, the closer their product is to 1."""
    import numpy as np
    tokenizer, session = model()
    out = []
    for i in range(0, len(texts), 16):
        rows = tokenizer.encode_batch(texts[i:i + 16])
        mask = np.array([r.attention_mask for r in rows])
        ids = np.array([r.ids for r in rows])
        words = session.run(None, {"input_ids": ids, "attention_mask": mask, "token_type_ids": np.zeros_like(ids)})[0]
        mean = (words * mask[..., None]).sum(1) / mask.sum(1, keepdims=True)
        out.append(mean / np.linalg.norm(mean, axis=1, keepdims=True))
    return np.concatenate(out)


@functools.lru_cache(maxsize=1)
def indexed():
    """Two vectors per object, for what it is and for how its text starts; calculated once, in about 5 seconds."""
    from search import GENERATED, graph
    docs = [d for d, _ in graph()[2]]
    return (vectors([f"{d.stem}. {d.meta.get('summary') or d.meta.get('definition') or ''}" for d in docs]),
            vectors([f"{d.stem}. {GENERATED.sub('', d.body)[:BODY_START]}" for d in docs]))


def similarities(query: str) -> list[float]:
    """How close the question is to each object, in the order of the search index."""
    import numpy as np
    what, text = indexed()
    asked = vectors([query])[0]
    return np.maximum(what @ asked, text @ asked).tolist()


def download() -> None:
    FOLDER.mkdir(parents=True, exist_ok=True)
    for name, (path, checksum) in FILES.items():
        with urllib.request.urlopen(SOURCE + path, timeout=60) as r:
            data = r.read()
        if hashlib.sha256(data).hexdigest() != checksum:
            sys.exit(f"{SOURCE + path} is not the file that was expected. Nothing was saved; do not use it.")
        part = FOLDER / f"{name}.part"
        part.write_bytes(data)
        part.replace(FOLDER / name)
        print(f"saved {FOLDER / name} ({len(data) / 1e6:.0f} MB)")


if __name__ == "__main__":
    download()
    print("ready: search now also uses meaning" if ready() else "now install the packages: pip install -r 00-system/validation/requirements-embeddings.txt")

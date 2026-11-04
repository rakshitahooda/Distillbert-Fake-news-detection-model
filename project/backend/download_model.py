"""Download an attributed third-party classifier, never the lost original."""
import hashlib
from pathlib import Path
from urllib.request import urlopen

MODEL_NAME = "GhostFaith/distilbert-fakenews"
MODEL_REVISION = "afb185f7e73f2d3e2a09974dfc1b4e3c700fa50c"
MODEL_DIR = Path(__file__).resolve().parents[1] / "replacement_model"
FILE_HASHES = {'README.md': 'c71ae1e948054f56dea29dfe96b9975254bd89d3b05038f43714540bfb8632de', 'config.json': '87a21f9d89bbe8fc59fb374dad39ad02afe707f624e6a6e08d3b68fdc7202393', 'tokenizer.json': 'cb374d6bc042c22455946f4e09a89d29882a199fdaf8fb25be00dc8b8857a448', 'tokenizer_config.json': 'e1c2a61a99bda00f6c55303a210b30e2f92dcf8b555e215812e2eb583e177ffd', 'model.safetensors': 'f3385456fd059b4963215be3213164553dc584a094fc53c0e81973e52f0ddf26'}


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_model(directory=MODEL_DIR):
    directory = Path(directory)
    for name, expected in FILE_HASHES.items():
        path = directory / name
        if not path.is_file() or file_hash(path) != expected:
            raise RuntimeError(f"Replacement asset missing or changed: {name}. Run download_model.py.")


def download(directory=MODEL_DIR):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for name, expected in FILE_HASHES.items():
        destination = directory / name
        if destination.is_file() and file_hash(destination) == expected:
            continue
        url = f"https://huggingface.co/{MODEL_NAME}/resolve/{MODEL_REVISION}/{name}"
        temporary = destination.with_name(destination.name + ".partial")
        try:
            with urlopen(url, timeout=180) as response, temporary.open("wb") as output:
                for chunk in iter(lambda: response.read(1024 * 1024), b""):
                    output.write(chunk)
            if file_hash(temporary) != expected:
                raise RuntimeError(f"Checksum mismatch for {name}; not installing the file.")
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)
    verify_model(directory)
    print(f"Verified replacement {MODEL_NAME}@{MODEL_REVISION}; original not recovered.")


if __name__ == "__main__":
    download()

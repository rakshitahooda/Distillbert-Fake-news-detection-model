# DistilBERT news classification demo

Flask serves the interface and `/predict` on one origin. The original trained weights were lost. Configuration and tokenizer files under `my_fake_news_model/` are retained as historical project assets, but are not a functioning model export.

## Explicit replacement, not recovery

This version uses [GhostFaith/distilbert-fakenews](https://huggingface.co/GhostFaith/distilbert-fakenews), developed by Amey Dande, with an MIT declaration in its model card. The source card is retained with the downloaded files. It describes a DistilBERT classifier fine-tuned on English WELFake data. This is third-party work, not a recovery of or training result from this project.

Revision: `afb185f7e73f2d3e2a09974dfc1b4e3c700fa50c`. An explicit downloader pins this revision and checks SHA-256 for every asset. The 267,832,560-byte `model.safetensors` has SHA-256 `f3385456fd059b4963215be3213164553dc584a094fc53c0e81973e52f0ddf26`. Weights stay in ignored `project/replacement_model/`, not Git.

## Run

From the repository root, tested with Python 3.12 on Linux CPU:

```bash
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r project/backend/requirements.txt
python project/backend/download_model.py
python project/backend/app.py
```

For a smaller CPU-only PyTorch install, install `torch==2.8.0` from PyTorch's CPU wheel index first. The downloader needs internet access and around 268 MB for weights, plus tokenizer assets. The application uses local files only and makes no inference-time network calls. It never falls back to an untrained classifier.

Open http://127.0.0.1:5003. Do not open the HTML directly: Flask serves its stylesheet and JavaScript, and the frontend posts to same-origin `/predict`. For a separate frontend host, set `window.FAKE_NEWS_API_URL` before loading `script.js`.

Missing or changed assets return `503`, without terminating Flask. `/health` is `503 model_not_ready` before the first successful lazy model load and `200 ok` afterwards. API responses identify the replacement; health explicitly reports `original_recovered: false`.

## Test

```bash
python -m pip install pytest==8.4.2
python -m pytest project/backend/tests -q
# Optional real-model smoke test, after download and full dependency install:
RUN_MODEL_SMOKE=1 python -m pytest project/backend/tests -q
```

Regression tests cover invalid JSON, input types, empty input, missing assets, response shape, readiness, checksums and same-origin frontend serving. The opt-in smoke test checks that the actual checkpoint loads and returns an API response; it is not an accuracy evaluation.

## Interpretation and limitations

The source model card maps class 0 to `Real News` and class 1 to `Fake News`; inference uses its documented 256-token truncation. The UI and API identify the replacement. Long articles are truncated. These are learned dataset labels, not evidence that a claim is true or false. English/WELFake patterns may not generalize to other sources, languages, satire or recent events. No independent held-out accuracy evaluation or live deployment has been performed. The source's reported metrics are not independently reproduced here.

## License

This project code is released under the MIT License. See [LICENSE](../LICENSE) for the full text. The replacement model weights are third-party work from GhostFaith/distilbert-fakenews (Amey Dande), declared MIT in its model card; the pinned download in `project/backend/download_model.py` and its checksums govern the weights, which are not committed to Git. Model labels are predictions, not fact-checks.

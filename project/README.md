# DistilBERT news classification demo

Flask serves the HTML interface and `/predict` on one origin. The classifier uses only the local `my_fake_news_model` export; it does not silently substitute an untrained or unrelated model.

## Current model dependency

Configuration and tokenizer files are included. Trained weights are missing, and no working author release or shared download is provided here. Restore the original, compatible `model.safetensors` (or `pytorch_model.bin`) and any required shards inside `project/my_fake_news_model/`. A config or tokenizer is not a trained classifier. Retraining would be a separate task requiring the original dataset, preprocessing, label mapping, training and evaluation procedure.

Until weights are restored, the frontend opens normally but `/predict` returns a helpful `503`. `/health` reports `model_not_ready`; after the first successful lazy model load it reports `ok`. This is deliberate, not a successful inference test.

## Run

From the repository root, using Python 3.10 or newer:

```bash
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r project/backend/requirements.txt
python project/backend/app.py
```

Open http://127.0.0.1:5003. Do not open the HTML directly: Flask also serves its stylesheet and JavaScript, and the frontend posts to same-origin `/predict`. For an intentionally separate frontend host, set `window.FAKE_NEWS_API_URL` before loading `script.js`.

## Test

The API regression tests do not need model downloads or PyTorch; they exercise missing-model behavior and mock a successful response.

```bash
python -m pip install flask flask-cors pytest
python -m pytest project/backend/tests -q
```

These checks cover invalid JSON, input types, empty input, unavailable model assets, response shape, honest readiness and same-origin frontend serving. They do not measure classification accuracy or prove inference with the missing weights.

## Interpretation

Labels are model predictions, not fact-checks. The code retains the original mapping of class 0 to `Real News` and class 1 to `Fake News`; verify that mapping against the original trained model before relying on outputs. Any evaluation requires a suitable held-out dataset.

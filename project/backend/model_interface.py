"""Local-only inference with an explicitly attributed replacement model.

The original trained export was lost. No network calls or random classifier
initialization are allowed during a prediction; run download_model.py first.
"""
from pathlib import Path
from threading import Lock
from download_model import verify_model

MODEL_NAME = "GhostFaith/distilbert-fakenews"
MODEL_REVISION = "afb185f7e73f2d3e2a09974dfc1b4e3c700fa50c"
MODEL_PATH = str(Path(__file__).resolve().parents[1] / "replacement_model")
LABELS = {0: "Real News", 1: "Fake News"}  # Published model card's mapping.
MAX_LENGTH = 256  # Published model card's inference setting.
_load_lock = Lock()
tokenizer = None
model = None
_model_ready = False


def _load_model():
    global tokenizer, model, _model_ready
    if _model_ready:
        return
    path = Path(MODEL_PATH)
    if not (path / "model.safetensors").is_file():
        raise RuntimeError("Replacement model weights are missing. Run python project/backend/download_model.py first; the original model was not recovered.")
    verify_model(path)
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    try:
        loaded_tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True, trust_remote_code=False)
        loaded_model, info = AutoModelForSequenceClassification.from_pretrained(
            path, local_files_only=True, trust_remote_code=False,
            use_safetensors=True, output_loading_info=True,
        )
        if info.get("missing_keys") or info.get("mismatched_keys") or info.get("unexpected_keys") or info.get("error_msgs"):
            raise ValueError("Checkpoint does not exactly match the classifier architecture")
        if loaded_model.config.num_labels != 2:
            raise ValueError("Expected a binary classifier")
        loaded_model.eval()
    except Exception as exc:
        raise RuntimeError("Replacement model could not load. Re-run download_model.py and check the documented dependencies.") from exc
    tokenizer, model = loaded_tokenizer, loaded_model
    _model_ready = True


def _ensure_model_loaded():
    with _load_lock:
        _load_model()


def model_status():
    return {"ready": _model_ready, "model": MODEL_NAME, "revision": MODEL_REVISION,
            "replacement": True, "original_recovered": False}


def predict(text: str) -> str:
    text = (text or "").strip()
    if not text:
        raise ValueError("No text provided")
    _ensure_model_loaded()
    import torch
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=MAX_LENGTH, return_token_type_ids=False)
    with torch.inference_mode():
        logits = model(**inputs).logits
    return LABELS[int(logits.argmax(dim=1).item())]

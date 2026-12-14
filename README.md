# DistilBERT news classification demo

A Flask API and browser interface for educational news classification. The full setup, model pinning and test instructions live in [project/README.md](project/README.md).

The original trained model was lost. This version offers a clearly attributed third-party replacement: [GhostFaith/distilbert-fakenews](https://huggingface.co/GhostFaith/distilbert-fakenews) by Amey Dande, declared MIT in its model card. It is not the original model and was not trained by this repository's author. The pinned, checksum-verified download is explicit; weights are not committed to Git.

Model labels are predictions, not independent fact-checks. Do not use this demo to verify whether a specific claim is true.

## Run and test

From the repository root, using the commands for your shell.

### macOS/Linux

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r project/backend/requirements.txt
python project/backend/download_model.py
python project/backend/app.py
```

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r project/backend/requirements.txt
python project/backend/download_model.py
python project/backend/app.py
```

Open http://127.0.0.1:5003. Do not open the HTML directly: Flask serves the interface on one origin.

With the virtual environment still activated, run the tests from the repository root. The same commands work in both shells:

```sh
python -m pip install pytest==8.4.2
python -m pytest project/backend/tests -q
```

## Project layout

- `project/backend/` - Flask API, model interface and tests.
- `project/frontend/` - browser interface served by Flask.
- `project/my_fake_news_model/` - historical configuration and tokenizer assets; not a functioning model export.
- `project/replacement_model/` - downloaded replacement weights; ignored by Git.

## License

Project code is released under the MIT License; see [LICENSE](LICENSE). Replacement-model weights are third-party and governed by the pinned download in [project/README.md](project/README.md).

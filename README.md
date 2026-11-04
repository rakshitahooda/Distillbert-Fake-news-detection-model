# DistilBERT news classification demo

A Flask API and browser interface for an educational, fine-tuned DistilBERT classifier. See [setup and testing](project/README.md).

The repository contains tokenizer and configuration files, but **not the trained weights**. The server can open the interface without them; predictions return a clear `503` until the original trained export is restored. No working model download is supplied in this repository.

Model labels are predictions, not independent fact-checks. Do not use this demo to verify whether a specific claim is true.

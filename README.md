# DistilBERT news classification demo

A Flask API and browser interface for educational news classification. See [setup and testing](project/README.md).

The original trained model was lost. This version offers a clearly attributed third-party replacement: [GhostFaith/distilbert-fakenews](https://huggingface.co/GhostFaith/distilbert-fakenews) by Amey Dande, declared MIT in its model card. It is not the original model and was not trained by this repository's author. The pinned, checksum-verified download is explicit; weights are not committed to Git.

Model labels are predictions, not independent fact-checks. Do not use this demo to verify whether a specific claim is true.

Project code is released under the MIT License; see [LICENSE](LICENSE). Replacement-model weights are third-party and governed by the pinned download in [project/README.md](project/README.md).

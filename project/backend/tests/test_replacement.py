import os
from pathlib import Path
import sys
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import download_model


def test_checksum_verification_detects_changes(tmp_path, monkeypatch):
    asset = tmp_path / 'sample'
    asset.write_text('expected')
    monkeypatch.setattr(download_model, 'FILE_HASHES', {'sample': download_model.file_hash(asset)})
    download_model.verify_model(tmp_path)
    asset.write_text('changed')
    with pytest.raises(RuntimeError, match='missing or changed'):
        download_model.verify_model(tmp_path)


@pytest.mark.skipif(os.getenv('RUN_MODEL_SMOKE') != '1', reason='Explicit real-model smoke test')
def test_actual_replacement_inference():
    import app
    client = app.app.test_client()
    for text in ['The Earth revolves around the Sun.', 'Scientists discover the moon is made entirely of cheese.']:
        response = client.post('/predict', json={'text': text})
        assert response.status_code == 200
        assert response.json['model'] == download_model.MODEL_NAME
        assert response.json['replacement'] is True
        assert response.json['prediction'] in {'Real News', 'Fake News'}
    assert client.get('/health').json['original_recovered'] is False
    assert client.get('/health').json['ready'] is True

from pathlib import Path
import sys
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as server
import model_interface


@pytest.fixture
def client():
    return server.app.test_client()


@pytest.mark.parametrize('payload', [[], [1], None, {}, {'text': 1}, {'text': '  '}])
def test_invalid_json_is_400(client, payload):
    assert client.post('/predict', json=payload).status_code == 400


def test_missing_weights_returns_503_not_process_exit(client, tmp_path, monkeypatch):
    monkeypatch.setattr(model_interface, 'MODEL_PATH', str(tmp_path))
    monkeypatch.setattr(model_interface, '_model_ready', False)
    response = client.post('/predict', json={'text': 'some news'})
    assert response.status_code == 503
    assert 'weights are missing' in response.json['error']
    assert client.get('/').status_code == 200


def test_prediction_response_contract(client, monkeypatch):
    monkeypatch.setattr(server, 'predict', lambda text: 'Real News')
    assert client.post('/predict', json={'text': 'a headline'}).json == {'prediction': 'Real News', 'model': model_interface.MODEL_NAME, 'replacement': True}


def test_health_does_not_claim_ready_without_model(client, monkeypatch):
    monkeypatch.setattr(model_interface, '_model_ready', False)
    assert client.get('/health').status_code == 503
    assert client.get('/health').json['ready'] is False


def test_same_origin_frontend(client):
    assert client.get('/').status_code == 200
    js = client.get('/script.js')
    assert js.status_code == 200
    assert b'127.0.0.1:5003' not in js.data
    assert b'"/predict"' in js.data

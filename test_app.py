import json
from app import app


def test_info():
    client = app.test_client()
    resp = client.get('/info')
    assert resp.status_code == 200
    assert resp.content_type == 'application/json'
    data = resp.get_json()
    assert data['app'] == 'Proyecto Capstone'
    assert 'version' in data


def test_mensaje_default():
    client = app.test_client()
    resp = client.post('/mensaje', json={})
    assert resp.status_code == 200
    assert resp.content_type == 'application/json'
    data = resp.get_json()
    assert 'Recibí tu mensaje' in data['respuesta']


def test_mensaje_custom():
    client = app.test_client()
    payload = {'mensaje': 'Hola mundo'}
    resp = client.post('/mensaje', json=payload)
    assert resp.status_code == 200
    assert resp.content_type == 'application/json'
    data = resp.get_json()
    assert 'Hola mundo' in data['respuesta']


def test_mensaje_requires_json():
    client = app.test_client()
    resp = client.post('/mensaje', data='plain text', headers={'Content-Type': 'text/plain'})
    assert resp.status_code == 400
    assert resp.content_type == 'application/json'
    data = resp.get_json()
    assert data.get('error') == 'Se esperaba JSON'

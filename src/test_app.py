import pytest
from app import app

@pytest.fixture
def client():
    # Cliente de teste providenciado pelo Flask
    with app.test_client() as client:
        yield client

# Teste de Sucesso: Listar todos
def test_listar_produtos(client):
    resposta = client.get('/produtos')
    assert resposta.status_code == 200
    assert isinstance(resposta.get_json(), list)

# Teste de Sucesso: Buscar por ID
def test_buscar_produto_sucesso(client):
    resposta = client.get('/produtos/1')
    assert resposta.status_code == 200
    assert resposta.get_json()['nome'] == "Notebook"

# Teste de ID Inexistente (404)
def test_buscar_produto_inexistente(client):
    resposta = client.get('/produtos/9999')
    assert resposta.status_code == 404
    assert resposta.get_json() == {"erro": "Produto não encontrado"}

# Teste de ID Inválido (400)
def test_buscar_produto_id_invalido(client):
    resposta = client.get('/produtos/abc')
    assert resposta.status_code == 400
    assert "ID inválido" in resposta.get_json()['erro']
import pytest
from app import app

# Fixture para fornecer o cliente de teste do Flask
@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# 1. Deve retornar 200 ao buscar produto existente
def test_buscar_produto_existente(client):
    resposta = client.get('/produtos/1')
    assert resposta.status_code == 200
    # 4. Validar o conteúdo do retorno (get_json())
    dados = resposta.get_json()
    assert dados == {"id": 1, "nome": "Notebook", "preco": 3500}

# 2. Deve retornar 404 para produto inexistente
def test_buscar_produto_inexistente(client):
    resposta = client.get('/produtos/999')
    assert resposta.status_code == 404
    dados = resposta.get_json()
    assert dados == {"erro": "Produto não encontrado"}

# 3. Deve retornar 400 para ID inválido (string)
def test_buscar_produto_id_string(client):
    resposta = client.get('/produtos/abc')
    assert resposta.status_code == 400
    dados = resposta.get_json()
    assert dados == {"erro": "ID inválido"}

# 3. Deve retornar 400 para ID inválido (negativo)
# Nota: No Flask, dependendo da rota, o sinal '-' pode não ser capturado se não tratado.
def test_buscar_produto_id_negativo(client):
    resposta = client.get('/produtos/-1')
    # Como definimos <id> sem tipo, o Flask passa o '-1' como string, e isdigit() retorna False.
    assert resposta.status_code == 400
    dados = resposta.get_json()
    assert dados == {"erro": "ID inválido"}

# Adicional: Validar estrutura do JSON retornado
def test_validar_estrutura_json(client):
    resposta = client.get('/produtos/2')
    dados = resposta.get_json()
    assert "id" in dados
    assert "nome" in dados
    assert "preco" in dados
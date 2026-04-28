import pytest
from app_livros import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

# Teste de Caminho Feliz: POST /livros
def test_cadastrar_livro_sucesso(client):
    novo = {"nome": "1984", "autor": "George Orwell", "genero": "Distopia"}
    res = client.post('/livros', json=novo)
    assert res.status_code == 201
    dados = res.get_json()
    assert dados['nome'] == "1984"
    assert 'id' in dados

# Teste de Validação de Dados: Falta campo obrigatório
def test_cadastrar_livro_sem_autor(client):
    incompleto = {"nome": "O Hobbit", "genero": "Fantasia"} # Faltando autor
    res = client.post('/livros', json=incompleto)
    assert res.status_code == 400
    assert res.get_json()['erro'] == "Campos obrigatórios: nome, autor e genero"

# Teste de Caminho Triste: GET /livros/:id inexistente
def test_buscar_livro_inexistente(client):
    res = client.get('/livros/9999')
    assert res.status_code == 404
    assert res.get_json()['erro'] == "Livro não encontrado"

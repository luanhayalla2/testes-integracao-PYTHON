import pytest
from app_biblioteca import app

@pytest.fixture
def client():
    # Configura o app para o modo de teste
    app.config['TESTING'] = True
    # Fornece um cliente de teste do Flask
    with app.test_client() as client:
        yield client

# [DESAFIO] Teste de Caminho Feliz: Cadastrar livro com sucesso
def test_cadastrar_livro_sucesso(client):
    novo_livro = {
        "nome": "O Senhor dos Anéis",
        "autor": "J.R.R. Tolkien",
        "genero": "Fantasia"
    }
    # Faz o POST para cadastrar o livro
    resposta = client.post('/livros', json=novo_livro)
    
    # Validações
    assert resposta.status_code == 201
    dados = resposta.get_json()
    assert dados['nome'] == novo_livro['nome']
    assert dados['autor'] == novo_livro['autor']
    assert 'id' in dados  # Verifica se o ID foi gerado internamente

# [DESAFIO] Teste de Validação de Dados: Faltando campo obrigatório (autor)
def test_cadastrar_livro_sem_autor(client):
    livro_incompleto = {
        "nome": "1984",
        "genero": "Distopia"
        # O campo 'autor' está faltando propositalmente
    }
    # Faz o POST tentando cadastrar dados inválidos
    resposta = client.post('/livros', json=livro_incompleto)
    
    # Validações
    assert resposta.status_code == 400
    dados = resposta.get_json()
    assert "erro" in dados
    assert dados["erro"] == "Os campos nome, autor e genero são obrigatórios"

# [DESAFIO] Teste de Caminho Triste: Buscar ID de livro não cadastrado
def test_buscar_livro_inexistente(client):
    id_inexistente = 9999
    # Tenta buscar um livro que não existe
    resposta = client.get(f'/livros/{id_inexistente}')
    
    # Validações
    assert resposta.status_code == 404
    dados = resposta.get_json()
    assert dados["erro"] == "Livro não encontrado"

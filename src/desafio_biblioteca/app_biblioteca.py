from flask import Flask, jsonify, request

# Inicializa o aplicativo Flask para a biblioteca
app = Flask(__name__)

# Banco de dados simulado em memória
livros = []
proximo_id = 1

# Rota POST para cadastrar um novo livro
@app.route('/livros', methods=['POST'])
def cadastrar_livro():
    dados = request.get_json()
    
    # Validação dos campos obrigatórios
    if not dados or not dados.get('nome') or not dados.get('autor') or not dados.get('genero'):
        return jsonify({"erro": "Os campos nome, autor e genero são obrigatórios"}), 400
        
    global proximo_id
    novo_livro = {
        "id": proximo_id,
        "nome": dados['nome'],
        "autor": dados['autor'],
        "genero": dados['genero']
    }
    
    # Adiciona o livro à nossa lista
    livros.append(novo_livro)
    proximo_id += 1
    
    # Retorna o livro cadastrado com status 201 (Created)
    return jsonify(novo_livro), 201

# Rota GET para buscar um livro pelo seu ID
@app.route('/livros/<int:id>', methods=['GET'])
def buscar_livro(id):
    # Procura o livro na lista
    livro = next((l for l in livros if l['id'] == id), None)
    
    # Se não encontrar, retorna erro 404 formatado
    if not livro:
        return jsonify({"erro": "Livro não encontrado"}), 404
        
    # Se encontrar, retorna o livro com status 200 (OK)
    return jsonify(livro), 200

if __name__ == '__main__':
    app.run(debug=True)

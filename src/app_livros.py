from flask import Flask, jsonify, request
from livros import livros_db

app = Flask(__name__)

@app.route('/livros/<int:id>', methods=['GET'])
def buscar_livro(id):
    livro = next((l for l in livros_db if l['id'] == id), None)
    if not livro:
        return jsonify({"erro": "Livro não encontrado"}), 404
    return jsonify(livro), 200

@app.route('/livros', methods=['POST'])
def cadastrar_livro():
    dados = request.get_json()
    
    # Validação de Dados: Verifica se todos os campos estão presentes
    if not dados or not dados.get('nome') or not dados.get('autor') or not dados.get('genero'):
        return jsonify({"erro": "Campos obrigatórios: nome, autor e genero"}), 400
        
    novo_livro = {
        "id": len(livros_db) + 1,
        "nome": dados['nome'],
        "autor": dados['autor'],
        "genero": dados['genero']
    }
    livros_db.append(novo_livro)
    return jsonify(novo_livro), 201

if __name__ == '__main__':
    app.run()

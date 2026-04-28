from flask import Flask, jsonify, request
from produtos import produtos_db

# Inicializa o aplicativo Flask
app = Flask(__name__)

# Rota principal para listagem de produtos (Método GET)
@app.route('/produtos', methods=['GET'])
def listar_produtos():
    return jsonify(produtos_db), 200

# Rota para buscar produto por ID com tratamento de erros
@app.route('/produtos/<id_bruto>', methods=['GET'])
def buscar_produto(id_bruto):
    try:
        id_numerico = int(id_bruto)
        if id_numerico <= 0:
            raise ValueError()
    except ValueError:
        # Erro 400 se o ID não for um número válido
        return jsonify({"erro": "ID inválido. Deve ser um número positivo."}), 400

    produto = next((p for p in produtos_db if p['id'] == id_numerico), None)
    
    if not produto:
        # Erro 404 padronizado conforme o desafio
        return jsonify({"erro": "Produto não encontrado"}), 404
        
    return jsonify(produto), 200

if __name__ == '__main__':
    app.run()
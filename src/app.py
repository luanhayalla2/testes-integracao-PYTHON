from flask import Flask, jsonify, request
from produtos import produtos_db

app = Flask(__name__)

# Rota para buscar produto por ID com validações customizadas
@app.route('/produtos/<id>', methods=['GET'])
def buscar_produto(id):
    # 1. Validação de ID: Deve ser numérico
    # (Usamos a rota como string para capturar 'abc' e tratar manualmente)
    if not id.isdigit():
        # Retorna 400 para IDs não numéricos
        return jsonify({"erro": "ID inválido"}), 400
    
    id_num = int(id)
    
    # 2. Validação de ID: Não pode ser negativo
    if id_num < 0:
        return jsonify({"erro": "ID inválido"}), 400
        
    # 3. Busca do produto no banco em memória
    produto = next((p for p in produtos_db if p['id'] == id_num), None)
    
    # 4. Tratamento de produto não encontrado
    if not produto:
        return jsonify({"erro": "Produto não encontrado"}), 404
        
    # 5. Retorno de sucesso
    return jsonify(produto), 200

if __name__ == '__main__':
    app.run(debug=True)
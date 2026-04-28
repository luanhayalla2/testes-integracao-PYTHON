from flask import Flask, jsonify, request
from produtos import produtos_db

# Inicializa o aplicativo Flask
app = Flask(__name__)

# Rota principal para listagem de produtos (Método GET)
@app.route('/produtos', methods=['GET'])
def listar_produtos():
    # Retorna o banco de dados de produtos no formato JSON acompanhado do status 200 (OK)
    return jsonify(produtos_db), 200

# Executa o servidor de desenvolvimento apenas se o arquivo for executado diretamente
if __name__ == '__main__':
    app.run()
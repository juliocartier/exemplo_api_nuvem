from flask import Flask, jsonify
import os

app = Flask(__name__)

# Rota principal para testar se o servidor está no ar
@app.route('/')
def home():
    return jsonify({
        "mensagem": "Olá da Nuvem! A API está online.",
        "status": "ativo",
        "camada": "Back-end / Servidor de Aplicação"
    })

# Rota simulando uma consulta a um Banco de Dados
@app.route('/api/dados')
def get_dados():
    # Em um cenário real, isso viria da "Camada de Armazenamento"
    dados_simulados = [
        {"id": 1, "servico": "Instância EC2", "tipo": "IaaS"},
        {"id": 2, "servico": "Google App Engine", "tipo": "PaaS"},
        {"id": 3, "servico": "Amazon S3", "tipo": "Armazenamento"}
    ]
    return jsonify(dados_simulados)

if __name__ == '__main__':
    # O host='0.0.0.0' é o "pulo do gato" para a nuvem. 
    # Ele diz ao servidor para aceitar conexões de qualquer IP externo, não apenas do localhost.
    porta = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=porta, debug=True)
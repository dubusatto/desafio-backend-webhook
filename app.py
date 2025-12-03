from flask import Flask, request, jsonify

app = Flask(__name__)

mensagens = []

@app.route('/webhook', methods=['POST'])
def receber():
    dados = request.json
    mensagens.append(dados)
    print(f"Recebido: {dados}")
    return jsonify({"status": "ok"}), 201

@app.route('/mensagens', methods=['GET'])
def listar():
    return jsonify(mensagens), 200

if __name__ == '__main__':
    app.run(port=5000)
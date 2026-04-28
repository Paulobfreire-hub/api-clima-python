print("RODANDO ARQUIVO")

from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

dados_clima = []

# Registrar clima
@app.route("/clima", methods=["POST"])
def registrar_clima():
    data = request.json

    registro = {
        "cidade": data["cidade"],
        "temperatura": data["temperatura"],
        "condicao": data["condicao"],
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    dados_clima.append(registro)
    return jsonify({
        "mensagem": "Clima registrado com sucesso",
        "dados": registro
    })


# Consultar clima por cidade
@app.route("/clima/<cidade>", methods=["GET"])
def consultar_clima(cidade):
    resultados = [
        c for c in dados_clima
        if c["cidade"].lower() == cidade.lower()
    ]

    if not resultados:
        return jsonify({"erro": "Cidade não encontrada"}), 404

    return jsonify(resultados)


# Gerar alertas
@app.route("/alertas", methods=["GET"])
def gerar_alertas():
    alertas = []

    for c in dados_clima:
        if c["temperatura"] >= 35:
            alertas.append({
                "cidade": c["cidade"],
                "alerta": "Calor extremo"
            })

        if "chuva" in c["condicao"].lower():
            alertas.append({
                "cidade": c["cidade"],
                "alerta": "Possível chuva"
            })

    return jsonify(alertas)


# Rota inicial (só pra teste rápido no navegador)
@app.route("/")
def home():
    return "API de Clima rodando 🚀"


if __name__ == "__main__":
    app.run(debug=True)
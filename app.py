from flask import Flask, render_template, request, jsonify
from pysentimiento import create_analyzer

app = Flask(__name__)

# Cargar el modelo una sola vez
analyzer = create_analyzer(task="sentiment", lang="es")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analizar", methods=["POST"])
def analizar():
    data = request.get_json()
    texto = data.get("texto", "")
    resultado = analyzer.predict(texto)

    return jsonify({
        "texto": texto,
        "sentimiento": resultado.output,
        "probabilidades": {
            "positivo": resultado.probas["POS"],
            "neutral": resultado.probas["NEU"],
            "negativo": resultado.probas["NEG"]
        }
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
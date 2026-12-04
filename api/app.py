from flask import Flask, jsonify

app = Flask(__name__)

DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de procedimientos", "categoria": "Procedimientos", "estado": "vigente"},
    {"id": 2, "titulo": "Política de seguridad", "categoria": "Seguridad", "estado": "vigente"}
]

@app.route("/health")
def health():
    return jsonify({"status": "ok", "servicio": "api-documentos"})

@app.route("/api/documentos")
def documentos():
    return jsonify(DOCUMENTOS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

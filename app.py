from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/info", methods=["GET"])
def info():
    return jsonify({
        "app": "Proyecto Capstone",
        "version": "1.0",
        "autor": "Sofía Narváez Vargas"
    })

@app.route("/mensaje", methods=["POST"])
def mensaje():
    if not request.is_json:
        return jsonify({"error": "Se esperaba JSON"}), 400

    data = request.get_json()
    texto = data.get("mensaje", "Hola")
    return jsonify({"respuesta": f"Recibí tu mensaje: {texto}"})

if __name__ == "__main__":
    # Allow configuring host, port and debug via environment variables
    import os

    def _env_bool(name, default=True):
        val = os.environ.get(name)
        if val is None:
            return default
        return val.lower() in ("1", "true", "yes", "on")

    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    debug = _env_bool("FLASK_DEBUG", True)

    app.run(host=host, port=port, debug=debug)

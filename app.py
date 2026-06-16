from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "API Version Finale"})

@app.route("/api/v1/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/api/v1/version")
def version():
    return jsonify({"version": "1.0.0"})

if __name__ == "__main__":
    app.run(debug=True)

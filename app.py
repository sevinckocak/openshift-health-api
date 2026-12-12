from flask import Flask, jsonify
import socket, datetime

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify(status="UP",
                   pod=socket.gethostname(),
                   time=datetime.datetime.utcnow().isoformat())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

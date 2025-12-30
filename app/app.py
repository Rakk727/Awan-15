from flask import Flask, jsonify
import socket
import time

app = Flask(__name__)

@app.route("/")
def index():
    time.sleep(0.3)  # simulasi proses berat
    hostname = socket.gethostname()
    return jsonify({
        "message": "Request handled successfully",
        "handled_by": hostname
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
from flask import Flask, jsonify, request
from flask_wtf.csrf import CSRFProtect
from flask_cors import CORS
from db import get_songs
import os


app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*", "send_wildcard": "False"}}) # Compliant
csrf = CSRFProtect(app)

@app.route('/')
def songs():
    return get_songs()


@app.route('/health')
@csrf.exempt
def health():
    try:
        from db import open_connection
        conn = open_connection()
        if conn:
            conn.close()
            return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception:
        return jsonify({"status": "unhealthy"}), 500
    return jsonify({"status": "unhealthy", "error": "db connection failed"}), 500


if __name__ == '__main__':
    app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

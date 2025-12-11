from flask import Flask, jsonify
from flask_cors import CORS        # <-- add this

app = Flask(__name__)
CORS(app)                         # <-- add this

@app.route('/api/message')
def get_message():
    return jsonify({"message": "Hello from the API!", "status": "success"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

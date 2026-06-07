from flask import Flask
from flask_cors import CORS
import os
from routes import register_routes

app = Flask(__name__)
CORS(app)

# Register all API routes
register_routes(app)

if __name__ == '__main__':
    os.makedirs('reports', exist_ok=True)
    app.run(debug=True, port=5000)

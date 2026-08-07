from flask import Flask, jsonify
import os

app = Flask(__name__)

# Configuration
app.config['ENV'] = os.getenv('FLASK_ENV', 'development')
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', True)

@app.route('/', methods=['GET'])
def home():
    """Home endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'Welcome to DevOps-Week 02 Project',
        'version': '1.0.0'
    })

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'DevOps Application'
    })

@app.route('/api/info', methods=['GET'])
def info():
    """Application info endpoint"""
    return jsonify({
        'app_name': 'DevOps Week 02',
        'environment': app.config['ENV'],
        'version': '1.0.0'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

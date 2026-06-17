from flask import Flask, render_template, request, jsonify
import socket
import secrets
import string

app = Flask(__name__)

@app.route('/')
def home():
    pod_name = socket.gethostname()
    return render_template('index.html', pod_name=pod_name)

@app.route('/generate')
def generate():
    length = int(request.args.get('length', 16))
    use_upper = request.args.get('upper', 'true') == 'true'
    use_lower = request.args.get('lower', 'true') == 'true'
    use_digits = request.args.get('digits', 'true') == 'true'
    use_symbols = request.args.get('symbols', 'true') == 'true'

    length = max(4, min(length, 64))

    pool = ''
    if use_upper:   pool += string.ascii_uppercase
    if use_lower:   pool += string.ascii_lowercase
    if use_digits:  pool += string.digits
    if use_symbols: pool += "!@#$%^&*()-_=+[]{}"

    if not pool:
        pool = string.ascii_letters

    password = ''.join(secrets.choice(pool) for _ in range(length))
    return jsonify({"password": password})

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
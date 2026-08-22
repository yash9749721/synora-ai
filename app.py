import os
import sys
import time
import threading
import webbrowser
import socket
from flask import Flask, render_template, request, jsonify

# PyInstaller path fix
if getattr(sys, 'frozen', False):
    template_dir = os.path.join(sys._MEIPASS, 'templates')
else:
    template_dir = 'templates'

app = Flask(__name__, template_folder=template_dir)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/shutdown', methods=['POST'])
def shutdown():
    os._exit(0)
    return jsonify({"status": "success"})

def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]

def open_browser(port):
    time.sleep(1.5)
    webbrowser.open(f'http://127.0.0.1:{port}')

if __name__ == '__main__':
    free_port = find_free_port()
    threading.Thread(target=open_browser, args=(free_port,), daemon=True).start()
    app.run(host='127.0.0.1', port=free_port)
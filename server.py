# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 14:03:36 2025

@author: mthom
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Lexi webhook server is live!"})

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    print("📩 Received data:", data)

    # Just to confirm for now, we’ll return success
    return jsonify({"status": "received"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
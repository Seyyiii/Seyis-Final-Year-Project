#!/usr/bin/env python3
"""Flask inference endpoint. Usage: python serve.py"""
import time, joblib, numpy as np
from flask import Flask, request, jsonify

app = Flask(__name__)
model = joblib.load('rf_model.joblib')

FEATURES = ['duration','pkt_count','byte_count','avg_pkt_size','pkt_rate',
    'iat_mean','iat_std','flags_syn','flags_ack','flags_fin','flags_rst',
    'flags_psh','bytes_per_sec','fwd_pkt_count','bwd_pkt_count']

@app.route('/infer', methods=['POST'])
def infer():
    data = request.json
    X = np.array([[data.get(f, 0) for f in FEATURES]])
    start = time.time()
    label = model.predict(X)[0]
    proba = model.predict_proba(X)[0]
    elapsed = (time.time() - start) * 1000
    return jsonify({
        'label': str(label),
        'anomaly_score': float(1 - max(proba)),
        'confidence': float(max(proba)),
        'model_id': 'rf-baseline-v1',
        'inference_time_ms': round(elapsed, 2)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

@app.route('/')
def home():
    return "AI Network Intrusion Detection System Running"

app = Flask(__name__)

@app.route('/')
def home():
    return "AI Network Intrusion Detection System Running"    
#!/usr/bin/env python3
"""Evaluate models. Usage: python evaluate.py --model rf_model.joblib --label-col label"""
import time, argparse, pandas as pd, numpy as np, joblib
from sklearn.metrics import precision_score, recall_score, f1_score, confusion_matrix, roc_auc_score

NUMERIC_COLS = ['duration','pkt_count','byte_count','avg_pkt_size','pkt_rate',
    'iat_mean','iat_std','flags_syn','flags_ack','flags_fin','flags_rst',
    'flags_psh','bytes_per_sec','fwd_pkt_count','bwd_pkt_count']

p = argparse.ArgumentParser()
p.add_argument('--model', default='rf_model.joblib')
p.add_argument('--label-col', default='label')
args = p.parse_args()

test = pd.read_csv('test.csv')
X, y_true = test[NUMERIC_COLS], test[args.label_col]
model = joblib.load(args.model)

start = time.time()
y_pred = model.predict(X)
elapsed = (time.time() - start) / len(X) * 1000

print(f"Precision: {precision_score(y_true, y_pred, average='macro'):.3f}")
print(f"Recall: {recall_score(y_true, y_pred, average='macro'):.3f}")
print(f"F1: {f1_score(y_true, y_pred, average='macro'):.3f}")
print(f"Inference latency: {elapsed:.2f} ms/sample")
print(f"Confusion Matrix:\n{confusion_matrix(y_true, y_pred)}")

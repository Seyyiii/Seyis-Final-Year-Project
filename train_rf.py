#!/usr/bin/env python3
"""Train RandomForest classifier. Usage: python train_rf.py --label-col label"""
import pandas as pd, joblib, argparse
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

NUMERIC_COLS = ['duration','pkt_count','byte_count','avg_pkt_size','pkt_rate',
    'iat_mean','iat_std','flags_syn','flags_ack','flags_fin','flags_rst',
    'flags_psh','bytes_per_sec','fwd_pkt_count','bwd_pkt_count']

p = argparse.ArgumentParser(); p.add_argument('--label-col', default='label')
args = p.parse_args()

train = pd.read_csv('train.csv')
X, y = train[NUMERIC_COLS], train[args.label_col]
rf = RandomForestClassifier(n_estimators=100, max_depth=20, random_state=42, n_jobs=-1)
scores = cross_val_score(rf, X, y, cv=5, scoring='f1_macro')
print(f"CV F1: {scores.mean():.3f} ± {scores.std():.3f}")
rf.fit(X, y)
joblib.dump(rf, 'rf_model.joblib')
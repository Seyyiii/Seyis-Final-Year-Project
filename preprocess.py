#!/usr/bin/env python3
"""Preprocess flows into train/val/test splits. Usage: python preprocess.py flows.csv --label-col label"""
import argparse, logging
import joblib
import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

logging.basicConfig(level=logging.INFO)

NUMERIC_COLS = ['duration','pkt_count','byte_count','avg_pkt_size','pkt_rate',
    'iat_mean','iat_std','flags_syn','flags_ack','flags_fin','flags_rst',
    'flags_psh','bytes_per_sec','fwd_pkt_count','bwd_pkt_count']

def preprocess(input_csv, label_col=None):
    df = pd.read_csv(input_csv)
    for c in NUMERIC_COLS:
        if c not in df.columns: df[c] = 0
    df[NUMERIC_COLS] = df[NUMERIC_COLS].fillna(0)
    
    scaler = StandardScaler()
    df[NUMERIC_COLS] = scaler.fit_transform(df[NUMERIC_COLS])
    
    if label_col and label_col in df.columns:
        train, temp = train_test_split(df, test_size=0.3, stratify=df[label_col], random_state=42)
        val, test = train_test_split(temp, test_size=0.5, stratify=temp[label_col], random_state=42)
    else:
        train, temp = train_test_split(df, test_size=0.3, random_state=42)
        val, test = train_test_split(temp, test_size=0.5, random_state=42)
    
    train.to_csv('train.csv', index=False)
    val.to_csv('val.csv', index=False)
    test.to_csv('test.csv', index=False)
    logging.info(f"Split: train={len(train)}, val={len(val)}, test={len(test)}")

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('input'); p.add_argument('--label-col', default=None)
    args = p.parse_args()
    preprocess(args.input, args.label_col)

def preprocess_for_prediction(input_csv):
    df = pd.read_csv(input_csv)

    for c in NUMERIC_COLS:
        if c not in df.columns:
            df[c] = 0

    df[NUMERIC_COLS] = df[NUMERIC_COLS].fillna(0)

    scaler = StandardScaler()
    df[NUMERIC_COLS] = scaler.fit_transform(df[NUMERIC_COLS])

    return df[NUMERIC_COLS]
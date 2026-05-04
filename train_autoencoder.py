#!/usr/bin/env python3
"""Train autoencoder for anomaly detection. Usage: python train_autoencoder.py"""
import numpy as np, pandas as pd
from tensorflow import keras
from tensorflow.keras import layers

NUMERIC_COLS = ['duration','pkt_count','byte_count','avg_pkt_size','pkt_rate',
    'iat_mean','iat_std','flags_syn','flags_ack','flags_fin','flags_rst',
    'flags_psh','bytes_per_sec','fwd_pkt_count','bwd_pkt_count']

train = pd.read_csv('train.csv')[NUMERIC_COLS].values
val = pd.read_csv('val.csv')[NUMERIC_COLS].values
n_features = train.shape[1]

encoder = keras.Sequential([
    layers.Dense(32, activation='relu', input_shape=(n_features,)),
    layers.Dense(16, activation='relu'),
    layers.Dense(8, activation='relu'),
])
decoder = keras.Sequential([
    layers.Dense(16, activation='relu', input_shape=(8,)),
    layers.Dense(32, activation='relu'),
    layers.Dense(n_features, activation='linear'),
])
autoencoder = keras.Sequential([encoder, decoder])
autoencoder.compile(optimizer='adam', loss='mse')
autoencoder.fit(train, train, epochs=50, batch_size=256, validation_data=(val,val),
    callbacks=[keras.callbacks.ModelCheckpoint('autoencoder_best.keras', save_best_only=True)])
autoencoder.save('autoencoder_final.keras')

# Compute threshold
recon = autoencoder.predict(val)
errors = np.mean((val - recon)**2, axis=1)
threshold = np.percentile(errors, 95)
print(f"Anomaly threshold (95th pct): {threshold:.6f}")
np.save('ae_threshold.npy', threshold)

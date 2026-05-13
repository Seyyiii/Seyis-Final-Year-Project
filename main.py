from flask import Flask, render_template, request
import joblib
import numpy as np
import pandas as pd   # ✅ add this
from preprocess import preprocess_for_prediction 

app = Flask(__name__)

model = joblib.load("rf_model.joblib")
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/detect", methods=["POST"])
def detect():
    data = preprocess_for_prediction("flows.csv")

    prediction = model.predict(data)

    total = len(prediction)
    threats = sum(prediction)
    safe = total - threats

    if threats > 0:
        result = "Malicious Threat Detected ❌"
        attack_type = "Attack"
    else:
        result = "Normal Traffic ✅"
        attack_type = "Normal"

    accuracy = f"{(safe/total)*100:.2f}% Safe Traffic"

    return render_template(
        "index.html",
        result=result,
        attack_type=attack_type,
        accuracy=accuracy,
        total=total,
        threats=threats,
        safe=safe
    )

if __name__ == "__main__":
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
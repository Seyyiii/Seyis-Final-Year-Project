from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return "Flask Server is Running Successfully!"

# Optional: example route for preprocessing
@app.route("/preprocess")
def preprocess_page():
    return "Preprocessing Page Working!"

if __name__ == "__main__":
    app.run(debug=True)
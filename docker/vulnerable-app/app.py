from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from vulnerable app!"

@app.route("/secret")
def secret():
    return os.getenv("API_KEY", "no key found")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

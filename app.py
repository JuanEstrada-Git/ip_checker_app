from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/ip")
def get_ip():
    try:
        response = requests.get("https://httpbin.org/ip", timeout=5)
        response.raise_for_status()
        ip = response.json()["origin"]
        return jsonify({"ip": ip})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
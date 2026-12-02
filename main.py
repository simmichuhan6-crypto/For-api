
import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

SHOP = "my-api-kt5ymisu.myshopify.com"
TOKEN = os.getenv("shpua_b082b4dbe95c1f0792e1f19a4c551a6a")

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "message": "Shopify API is running"
    })

@app.route("/products")
def products():
    if not TOKEN:
        return jsonify({"error": "Shopify token missing"}), 500

    url = f"https://{SHOP}/admin/api/2026-10/products.json"

    headers = {
        "X-Shopify-Access-Token": TOKEN
    }

    response = requests.get(url, headers=headers, timeout=30)

    try:
        return jsonify(response.json()), response.status_code
    except ValueError:
        return jsonify({"error": "Invalid Shopify response"}), response.status_code

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

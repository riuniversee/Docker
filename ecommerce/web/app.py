from flask import Flask, jsonify
import requests

app = Flask(__name__)

# GANTI localhost JADI host.docker.internal 👇
SERVICE_A_URL = "http://host.docker.internal:8081/api/products"
SERVICE_B_URL = "http://host.docker.internal:8082/api/shipping"

@app.route("/checkout/<int:product_id>")
def checkout(product_id):
    try:
        # Panggil Service A
        product = requests.get(f"{SERVICE_A_URL}/{product_id}").json()
        
        # Panggil Service B
        shipping = requests.get(
            SERVICE_B_URL,
            params={"weight": product["weight"]}
        ).json()

        total = product["price"] + shipping["cost"]

        return jsonify({
            "product": product["name"],
            "price": product["price"],
            "shipping": shipping["cost"],
            "total": total,
            "status": "Success",
            "promo": product.get("promo", "No Promo") # Menampilkan bonus logika A
        })
    except Exception as e:
        return jsonify({"error": "Connection Failed", "details": str(e)}), 500

app.run(host="0.0.0.0", port=80)
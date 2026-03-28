from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/api/shipping")
def calculate_shipping():
    weight = float(request.args.get("weight", 0))
    
    # VARIASI LOGIKA 2: Tiered Shipping (Advanced Logic)
    if weight > 5:
        cost = weight * 10  # Cargo rate
        mode = "Cargo"
    elif weight > 0:
        cost = weight * 5   # Standard rate
        mode = "Standard"
    else:
        cost = 0
        mode = "Free"

    return jsonify({"cost": cost, "shipping_mode": mode})

app.run(host="0.0.0.0", port=80)
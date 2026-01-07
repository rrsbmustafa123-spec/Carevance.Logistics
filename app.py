from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

# ================================
# .NET API BASE URL
# ================================
DOTNET_API_BASE = "http://localhost:59592/api/orders"

# ================================
# New & Replacement Orders
# ================================
@app.route('/api/new_replacement')
def api_new_replacement():
    try:
        response = requests.get(
            f"{DOTNET_API_BASE}/new-replacement",
            timeout=5
        )
        response.raise_for_status()

        raw = response.json()

        # ✅ PascalCase → snake_case
        data = {
            "total": raw.get("Total", 0),
            "pending": raw.get("Pending", 0),
            "in_transit": raw.get("InTransit", 0),
            "delivered": raw.get("Delivered", 0)
        }

        return jsonify(data)

    except requests.exceptions.RequestException as e:
        return jsonify({
            "total": 0,
            "pending": 0,
            "in_transit": 0,
            "delivered": 0,
            "error": str(e)
        }), 500


# ================================
# Return Orders
# ================================
@app.route('/api/return_orders')
def api_return_orders():
    try:
        response = requests.get(
            f"{DOTNET_API_BASE}/returns",
            timeout=5
        )
        response.raise_for_status()

        raw = response.json()

        data = {
            "total": raw.get("Total", 0),
            "pending": raw.get("Pending", 0),
            "in_transit": raw.get("InTransit", 0),
            "delivered": raw.get("Delivered", 0)
        }

        return jsonify(data)

    except requests.exceptions.RequestException as e:
        return jsonify({
            "total": 0,
            "pending": 0,
            "in_transit": 0,
            "delivered": 0,
            "error": str(e)
        }), 500


# ================================
# Frontend
# ================================
@app.route('/')
def index():
    return render_template('index.html')


# ================================
# Run App
# ================================
if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)


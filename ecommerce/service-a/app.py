from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

# Fungsi untuk inisialisasi Database (Bonus Database)
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS products 
                      (id INTEGER PRIMARY KEY, name TEXT, price REAL, weight REAL)''')
    # Isi data jika kosong
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO products VALUES (1, 'Laptop', 1000, 2)")
        cursor.execute("INSERT INTO products VALUES (2, 'Phone', 500, 1)")
    conn.commit()
    conn.close()

@app.route("/api/products/<int:id>")
def get_product(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name, price, weight FROM products WHERE id=?", (id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({"error": "Product not found"}), 404

    product = {"name": row[0], "price": row[1], "weight": row[2]}

    # VARIASI LOGIKA 1: Diskon Otomatis (Advanced Logic)
    if product["price"] > 800:
        product["price"] *= 0.9  # Diskon 10%
        product["promo"] = "High Value Discount Applied"

    return jsonify(product)

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=80)
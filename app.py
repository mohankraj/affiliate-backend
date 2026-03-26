from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3
import os
from db import init_db

app = Flask(__name__)
CORS(app)

# Initialize database
init_db()

@app.route("/api/deals")
def get_deals():
    try:
        conn = sqlite3.connect("deals.db")
        c = conn.cursor()

        c.execute("""
        SELECT title, price, original_price, discount, image, link 
        FROM deals ORDER BY discount DESC
        """)

        rows = c.fetchall()
        conn.close()

        deals = []
        for r in rows:
            deals.append({
                "title": r[0],
                "price": r[1],
                "original_price": r[2],
                "discount": r[3],
                "image": r[4],
                "link": r[5]
            })

        return jsonify(deals)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/health")
def health_check():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
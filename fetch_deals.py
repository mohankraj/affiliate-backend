import sqlite3
from datetime import datetime
from amazon_api import fetch_amazon_deals
from db import init_db

def update_deals():
    # Initialize database if it doesn't exist
    init_db()
    conn = sqlite3.connect("deals.db")
    c = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    # Remove old deals
    c.execute("DELETE FROM deals WHERE date != ?", (today,))

    deals = fetch_amazon_deals()

    for d in deals:
        if d["discount"] >= 25:   # Filter for 25%+ discount
            c.execute("""
            INSERT INTO deals (title, price, original_price, discount, image, link, date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                d["title"],
                d["price"],
                d["original_price"],
                d["discount"],
                d["image"],
                d["link"],
                today
            ))

    conn.commit()
    conn.close()
    print(f"Updated deals for {today}")

if __name__ == "__main__":
    update_deals()
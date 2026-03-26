import requests

def fetch_amazon_deals():
    # Mock data with realistic Indian products and prices
    data = [
        {
            "title": "iQOO Z6 Lite 5G (Stellar Green, 6GB RAM, 128GB Storage)",
            "price": 13999,
            "original_price": 19999,
            "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=300&h=300&fit=crop",
            "link": "https://www.amazon.in/s?k=iqoo+z6+lite+5g"
        },
        {
            "title": "Dell Inspiron 3511 Laptop (Intel i5, 8GB RAM, 512GB SSD)",
            "price": 45999,
            "original_price": 79999,
            "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=300&h=300&fit=crop",
            "link": "https://www.amazon.in/s?k=dell+inspiron+3511+laptop"
        },
        {
            "title": "Sony WH-CH720N Wireless Noise Canceling Headphones",
            "price": 7999,
            "original_price": 12999,
            "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=300&h=300&fit=crop",
            "link": "https://www.amazon.in/s?k=sony+wh+ch720n+headphones"
        },
        {
            "title": "Samsung Galaxy Watch4 Classic (46mm, Bluetooth)",
            "price": 18999,
            "original_price": 28999,
            "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=300&h=300&fit=crop",
            "link": "https://www.amazon.in/s?k=samsung+galaxy+watch4+classic"
        },
        {
            "title": "Xiaomi Mi 11X Pro 5G (Cosmic Black, 8GB RAM, 128GB)",
            "price": 29999,
            "original_price": 39999,
            "image": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=300&h=300&fit=crop",
            "link": "https://www.amazon.in/s?k=xiaomi+mi+11x+pro"
        },
        {
            "title": "Apple AirPods Pro (2nd Generation) with MagSafe Case",
            "price": 21999,
            "original_price": 29900,
            "image": "https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=300&h=300&fit=crop",
            "link": "https://www.amazon.in/s?k=apple+airpods+pro+2nd+generation"
        }
    ]

    # Calculate discount percentage
    for item in data:
        item["discount"] = int(
            (item["original_price"] - item["price"]) / item["original_price"] * 100
        )

    return data
#!/usr/bin/env python3
"""
Generate 10,000+ rows of synthetic event data
Run: python scripts/generate_data.py
"""

import csv
import random
from datetime import datetime, timedelta

NUM_ROWS = 12000
OUTPUT_FILE = "data/events_data.csv"

event_types = ["purchase", "view", "click", "add_to_cart", "remove_from_cart"]
categories = ["electronics", "clothing", "books", "home", "sports", "toys", "beauty", "automotive"]
statuses = ["success", "pending", "failed", "retry"]
locations = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "Austin"]

def generate_row(row_id):
    timestamp = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365), hours=random.randint(0, 23))
    return {
        "record_id": f"REC_{row_id:06d}",
        "event_timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "event_type": random.choice(event_types),
        "user_id": f"user_{random.randint(1, 5000)}",
        "product_id": f"prod_{random.randint(1, 1000)}",
        "price": round(random.uniform(5.99, 999.99), 2),
        "quantity": random.randint(1, 10),
        "category": random.choice(categories),
        "location": random.choice(locations),
        "status": random.choice(statuses)
    }

# Write CSV
with open(OUTPUT_FILE, 'w', newline='') as f:
    fieldnames = ["record_id", "event_timestamp", "event_type", "user_id", "product_id", "price", "quantity", "category", "location", "status"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    
    for i in range(1, NUM_ROWS + 1):
        writer.writerow(generate_row(i))

print(f"Generated {NUM_ROWS} rows to {OUTPUT_FILE}")
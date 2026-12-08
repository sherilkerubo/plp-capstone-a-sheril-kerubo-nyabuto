"""Reproducible generator for Duka Electronics Track A Capstone dataset (>=5,000 rows)."""

from __future__ import annotations
import hashlib
import numpy as np
import pandas as pd


def _hash_phone(raw_phone: str, salt: str = "duka_kdpa_2026") -> str:
    return hashlib.sha256(f"{salt}:{raw_phone}".encode("utf-8")).hexdigest()[:16]


def generate_capstone_data(seed: int = 202606, n_customers: int = 1200, n_orders: int = 6200):
    """Generate customers and orders tables with realistic data-quality anomalies."""
    rng = np.random.default_rng(seed)
    counties_regions = {
        "Nairobi": "Nairobi Metro",
        "Kiambu": "Central & Mt. Kenya",
        "Mombasa": "Coast",
        "Kilifi": "Coast",
        "Nakuru": "Rift Valley",
        "Uasin Gishu": "Rift Valley",
        "Kisumu": "Nyanza",
    }
    counties = list(counties_regions.keys())
    county_probs = [0.34, 0.14, 0.14, 0.08, 0.12, 0.09, 0.09]
    signup_dates = pd.to_datetime("2024-07-01") + pd.to_timedelta(
        rng.integers(0, 540, n_customers), unit="D"
    )
    raw_phones = [f"+2547{rng.integers(10000000, 99999999)}" for _ in range(n_customers)]
    customers = pd.DataFrame({
        "customer_id": [f"CUST{i:04d}" for i in range(1, n_customers + 1)],
        "customer_token": [_hash_phone(p) for p in raw_phones],
        "segment": rng.choice(["Consumer", "SME / Office", "Campus / Creator"], n_customers, p=[0.62, 0.23, 0.15]),
        "home_county": rng.choice(counties, n_customers, p=county_probs),
        "signup_date": signup_dates.strftime("%Y-%m-%d"),
        "acquisition_channel": rng.choice(["Organic Search", "Paid Social", "Referral", "In-Store Promo"], n_customers, p=[0.35, 0.28, 0.19, 0.18]),
    })
    customers["region"] = customers["home_county"].map(counties_regions)
    products = {"Laptop": 65000, "Tablet": 28000, "Phone": 15000, "Headphones": 2500, "Charger": 1200}
    order_dates = pd.to_datetime("2025-07-01") + pd.to_timedelta(rng.integers(0, 365, n_orders), unit="D")
    chosen_cust = rng.choice(customers["customer_id"], n_orders)
    cust_county_map = customers.set_index("customer_id")["home_county"]
    orders = pd.DataFrame({
        "order_id": range(10001, 10001 + n_orders),
        "customer_id": chosen_cust,
        "order_date": order_dates.strftime("%Y-%m-%d"),
        "branch": [cust_county_map[c] if rng.random() < 0.82 else rng.choice(counties, p=county_probs) for c in chosen_cust],
        "product": rng.choice(list(products.keys()), n_orders, p=[0.24, 0.21, 0.20, 0.18, 0.17]),
        "quantity": rng.choice([1, 1, 2, 3, 4, 5], n_orders, p=[0.32, 0.24, 0.18, 0.12, 0.08, 0.06]),
        "channel": rng.choice(["In-store", "Online", "Phone order"], n_orders, p=[0.52, 0.37, 0.11]),
        "promo_applied": rng.choice(["Yes", "No"], n_orders, p=[0.27, 0.73]),
    })
    orders["unit_price"] = orders["product"].map(products).astype(str)
    idx = rng.choice(n_orders, 90, replace=False)
    orders.loc[idx[:25], "unit_price"] = np.nan
    orders.loc[idx[25:40], "unit_price"] = "N/A"
    orders.loc[idx[40:55], "channel"] = rng.choice(["online", "ONLINE ", "in-store", "In_Store"], 15)
    orders.loc[idx[55:70], "order_date"] = pd.to_datetime(orders.loc[idx[55:70], "order_date"]).dt.strftime("%Y/%m/%d")
    orders.loc[idx[70:80], "quantity"] = 25
    orders.loc[idx[80:90], "customer_id"] = "CUST9999"
    orders = pd.concat([orders, orders.sample(30, random_state=42)], ignore_index=True)
    customers.to_csv("data/customers.csv", index=False)
    orders.to_csv("data/orders_raw.csv", index=False)
    return customers, orders


if __name__ == "__main__":
    generate_capstone_data()

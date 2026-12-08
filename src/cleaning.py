"""Reusable cleaning pipeline for Duka Electronics Track A Capstone data."""

from __future__ import annotations
import numpy as np
import pandas as pd


def clean_capstone_data(
    orders: pd.DataFrame,
    customers: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, list[dict]]:
    """Clean orders and customer tables and return (clean_orders, clean_customers, log)."""
    log: list[dict] = []
    cust = customers.copy()
    cust["customer_id"] = cust["customer_id"].astype("string").str.strip()
    cust["signup_date"] = pd.to_datetime(cust["signup_date"], errors="coerce").dt.strftime("%Y-%m-%d")
    cust = cust.drop_duplicates(subset=["customer_id"], keep="first").reset_index(drop=True)

    df = orders.copy()
    raw_len = len(df)
    log.append({"step": "0_load", "dimension": "Baseline", "column": "all", "rows_affected": raw_len, "detail": f"Loaded {raw_len} raw order rows and {len(cust)} customer rows."})

    dup_mask = df.duplicated(subset=["order_id"], keep="first")
    dup_count = int(dup_mask.sum())
    df = df.loc[~dup_mask].copy()
    log.append({"step": "1_uniqueness", "dimension": "Uniqueness", "column": "order_id", "rows_affected": dup_count, "detail": f"Removed {dup_count} duplicate order_id rows; {len(df)} unique orders retained."})

    raw_ch = df["channel"].astype("string")
    norm_ch = raw_ch.str.strip().str.replace("_", " ", regex=False).str.title().replace({"Phone Order": "Phone order"})
    ch_changed = int((raw_ch != norm_ch).sum())
    df["channel"] = norm_ch
    log.append({"step": "2_consistency", "dimension": "Consistency", "column": "channel", "rows_affected": ch_changed, "detail": f"Standardized {ch_changed} channel labels."})

    raw_dt = df["order_date"].astype("string").str.strip()
    slash_dt = int(raw_dt.str.contains("/", na=False).sum())
    df["order_date"] = pd.to_datetime(raw_dt.str.replace("/", "-", regex=False), format="%Y-%m-%d", errors="coerce").dt.strftime("%Y-%m-%d")
    raw_up = df["unit_price"].astype("string").str.strip()
    up_num = pd.to_numeric(raw_up.replace({"N/A": np.nan, "n/a": np.nan, "": np.nan}), errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(1).astype(int)
    log.append({"step": "3_validity", "dimension": "Validity", "column": "order_date / unit_price", "rows_affected": slash_dt, "detail": f"Normalized {slash_dt} slash dates to ISO YYYY-MM-DD."})

    missing_up_mask = up_num.isna()
    missing_up_count = int(missing_up_mask.sum())
    df["price_imputed"] = missing_up_mask
    prod_medians = up_num.groupby(df["product"]).transform("median")
    df["unit_price"] = up_num.fillna(prod_medians).fillna(float(up_num.median())).round(2)
    df["revenue"] = (df["quantity"] * df["unit_price"]).round(2)
    log.append({"step": "4_completeness", "dimension": "Completeness", "column": "unit_price", "rows_affected": missing_up_count, "detail": f"Imputed {missing_up_count} missing unit_price values using product median."})

    q1 = float(df["revenue"].quantile(0.25))
    q3 = float(df["revenue"].quantile(0.75))
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr
    lower_fence = max(0.0, q1 - 1.5 * iqr)
    df["is_outlier"] = (df["revenue"] < lower_fence) | (df["revenue"] > upper_fence)
    outlier_count = int(df["is_outlier"].sum())
    log.append({"step": "5_accuracy", "dimension": "Accuracy", "column": "revenue", "rows_affected": outlier_count, "detail": f"Flagged {outlier_count} revenue outliers above upper IQR fence ({upper_fence:,.2f})."})

    valid_cust_set = set(cust["customer_id"].dropna())
    df["customer_id"] = df["customer_id"].astype("string").str.strip()
    unknown_cust_mask = ~df["customer_id"].isin(valid_cust_set)
    unknown_cust_count = int(unknown_cust_mask.sum())
    df["known_customer"] = ~unknown_cust_mask
    log.append({"step": "6_integrity", "dimension": "Integrity", "column": "customer_id", "rows_affected": unknown_cust_count, "detail": f"Flagged {unknown_cust_count} order rows referencing unregistered customer IDs."})

    cols = ["order_id", "customer_id", "known_customer", "order_date", "branch", "product", "quantity", "unit_price", "revenue", "channel", "promo_applied", "price_imputed", "is_outlier"]
    return df[cols].reset_index(drop=True), cust, log

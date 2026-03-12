"""
generate_data.py
Synthetic dataset generator for Milestone 4.
Generates e-commerce transaction data with seeded randomness for reproducibility.

Usage:
    python generate_data.py --rows 10000000 --output data/ --seed 42
    python generate_data.py --rows 1000 --output test_data/ --seed 42
"""

import argparse
import os
import time
import numpy as np
import pandas as pd

CATEGORIES      = ["electronics", "clothing", "food", "home", "sports", "books"]
REGIONS         = ["midwest", "northeast", "south", "west", "international"]
PAYMENT_METHODS = ["credit_card", "debit_card", "paypal", "crypto", "bank_transfer"]


def generate_data(rows: int, output_dir: str, seed: int, chunk_size: int = 500_000):
    """
    Generate synthetic transaction data and save as Parquet files.
    
    Args:
        rows       : Total number of rows to generate
        output_dir : Output directory for Parquet files
        seed       : Random seed for reproducibility
        chunk_size : Rows per Parquet file
    """
    os.makedirs(output_dir, exist_ok=True)
    rng        = np.random.default_rng(seed) 
    num_chunks = max(1, rows // chunk_size)
    remainder  = rows - (rows // chunk_size) * num_chunks

    print(f"Generating {rows:,} rows | seed={seed} | chunks={num_chunks}")
    t0 = time.time()

    for i in range(num_chunks):
        n          = (rows // num_chunks) + (remainder if i == num_chunks - 1 else 0)
        chunk_rng  = np.random.default_rng(int(rng.integers(0, 2**31)))

        start_id   = i * (rows // num_chunks)
        ids        = np.arange(start_id, start_id + n, dtype=np.int64)

        ts_start   = pd.Timestamp("2022-01-01").value // 10**9
        ts_end     = pd.Timestamp("2024-12-31").value // 10**9
        timestamps = chunk_rng.integers(ts_start, ts_end, size=n)

        df = pd.DataFrame({
            "transaction_id":    ids,
            "timestamp":         timestamps,
            "amount":            chunk_rng.exponential(75.0, n).round(2),
            "quantity":          chunk_rng.integers(1, 20, n),
            "discount_pct":      chunk_rng.uniform(0.0, 0.40, n).round(4),
            "customer_age":      chunk_rng.integers(18, 80, n),
            "session_seconds":   chunk_rng.exponential(180.0, n).round(1),
            "pages_visited":     chunk_rng.integers(1, 30, n),
            "prior_purchases":   chunk_rng.integers(0, 200, n),
            "rating":            chunk_rng.choice([1,2,3,4,5], n,
                                     p=[0.05,0.10,0.20,0.35,0.30]).astype(np.int8),
            "category":          [CATEGORIES[j] for j in chunk_rng.integers(0, len(CATEGORIES), n)],
            "region":            [REGIONS[j]    for j in chunk_rng.integers(0, len(REGIONS), n)],
            "payment_method":    [PAYMENT_METHODS[j] for j in chunk_rng.integers(0, len(PAYMENT_METHODS), n)],
            "is_returned":       chunk_rng.random(n) < 0.08,
            "is_first_purchase": chunk_rng.random(n) < 0.22,
            "is_mobile":         chunk_rng.random(n) < 0.55,
        })

        out_path = os.path.join(output_dir, f"part_{i:04d}.parquet")
        df.to_parquet(out_path, index=False, engine="pyarrow", compression="snappy")

        if (i + 1) % 5 == 0 or i == num_chunks - 1:
            print(f"  {100*(i+1)/num_chunks:.0f}% | chunk {i+1}/{num_chunks} | {time.time()-t0:.1f}s")

    total_mb = sum(
        os.path.getsize(os.path.join(output_dir, f))
        for f in os.listdir(output_dir) if f.endswith(".parquet")
    ) / 1e6
    print(f"\n✓ Done! {rows:,} rows → '{output_dir}' ({total_mb:.1f} MB) in {time.time()-t0:.1f}s")

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--rows",       type=int, default=10_000_000)
    p.add_argument("--output",     type=str, default="data/")
    p.add_argument("--seed",       type=int, default=42)
    p.add_argument("--chunk-size", type=int, default=500_000)
    return p.parse_args()

if __name__ == "__main__":
    args = parse_args()
    generate_data(args.rows, args.output, args.seed, args.chunk_size)
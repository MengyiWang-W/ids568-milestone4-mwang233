import sys
import json

def process_transaction(record):
    total_price = record["amount"] * record["quantity"]
    discount_amount = record["amount"] * record["discount_pct"]

    return {
        "customer_age": record["customer_age"],
        "total_price": total_price,
        "discount_amount": discount_amount
    }

def main():
    for line in sys.stdin:
        try:
            record = json.loads(line.strip())

            result = process_transaction(record)

            print(result)

        except Exception:
            continue

if __name__ == "__main__":
    main()
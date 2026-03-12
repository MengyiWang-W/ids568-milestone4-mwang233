import time
import json
import random

def generate_transaction():
    return {
        "customer_age": random.randint(18, 70),
        "amount": round(random.uniform(5, 100), 2),
        "quantity": random.randint(1, 5),
        "discount_pct": round(random.uniform(0, 0.3), 2)
    }

def main():
    while True:
        transaction = generate_transaction()

        # 只输出 JSON
        print(json.dumps(transaction), flush=True)

        time.sleep(1)

if __name__ == "__main__":
    main()
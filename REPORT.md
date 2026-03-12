# Milestone 4 Report
## Objective

The objective of this milestone is to implement a scalable data processing pipeline capable of performing feature engineering and aggregation on transaction datasets.

The project includes both:
- Batch processing pipeline
- Streaming pipeline simulation

---
# Batch Pipeline

The batch pipeline processes Parquet transaction files and generates aggregated customer-level features.

Main steps:
1. Load Parquet dataset
2. Perform feature engineering
3. Aggregate results
4. Save processed output

The pipeline is implemented using **Ray Data**, which allows distributed processing across multiple workers.

---

# Feature Engineering

Two new features are generated from the transaction dataset.

### Total Price

total_price = amount * quantity
Represents the total value of a transaction.

### Discount Amount

discount_amount = amount * discount_pct
Represents the monetary value of the discount applied to the transaction.

---

# Aggregation

Customer-level metrics are computed by grouping transactions by `customer_age`.

Aggregated features include:
- **avg_spent** – average transaction spending
- **total_spent** – total spending
- **transaction_count** – number of transactions

These features provide insight into spending behavior across different age groups.

---

# Performance Metrics

The pipeline was evaluated using both a small test dataset and a full dataset.

| Metric | Local Execution | Distributed Execution |
|------|------|------|
| Total Runtime | ~300 seconds | ~270 seconds |
| Shuffle Volume | N/A | ~120 MB |
| Peak Memory | ~3 GB | ~1 GB per worker |
| Worker Utilization | N/A | ~80–90% |
| Partitions Used | 1 | 32 |

Distributed execution shows better scalability when processing larger datasets.
---

# Runtime Performance
### Test Dataset

Example runtime:
Pipeline finished in ~15 seconds

### Full Dataset

Example runtime:
Pipeline finished in ~270 seconds

The increase in runtime is expected due to the significantly larger dataset size.
Distributed processing enables the workload to be split across multiple workers, improving scalability for large datasets.

---

# Architecture Analysis
## Reliability

Ray provides fault tolerance through task retry mechanisms.

If a worker fails during execution, Ray can re-run failed tasks on another worker.

This improves system reliability compared to single-machine pipelines.

---

## Cost Implications

Distributed systems introduce additional overhead:

- compute resources across multiple nodes
- network communication between workers
- shuffle operations during aggregation

Although distributed systems improve scalability, they also increase infrastructure cost.

---

## Trade-offs

Distributed processing provides clear benefits for large datasets but introduces overhead for smaller workloads.

Advantages:

- horizontal scalability
- improved parallel processing
- better performance on large datasets

Disadvantages:

- higher infrastructure cost
- additional coordination overhead
- more complex system architecture

---

## When Not to Use Distributed Processing

Distributed processing is not always beneficial.

For small datasets (for example less than 1GB), a single-machine pipeline may run faster because distributed frameworks introduce scheduling and communication overhead.

In such cases, local processing may be more efficient and simpler to maintain.

---

# Streaming Pipeline

A simple streaming pipeline was implemented using a producer-consumer architecture.

Components:

- **producer.py** – generates transaction records continuously
- **consumer.py** – receives records and performs feature calculations

Data flow:

Producer → Consumer → Feature Processing

For each incoming record, the consumer computes:

total_price
discount_amount

This demonstrates how real-time event processing systems compute features as data arrives.

---

# Conclusion

This project demonstrates a complete data engineering workflow including:

- distributed batch data processing
- feature engineering
- data aggregation
- streaming data simulation

The batch pipeline processes historical datasets efficiently, while the streaming pipeline illustrates how real-time data processing systems operate in modern data platforms.
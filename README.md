# IDS568 Milestone 4 – Distributed Data Pipeline
# Project Overview
This project implements a **distributed feature engineering pipeline** using Python.
The pipeline processes transaction data stored in Parquet files and generates aggregated customer-level features.

The system demonstrates two types of data processing:
1. **Batch processing pipeline** (using Ray Dataset)
2. **Streaming pipeline** (Producer–Consumer model)

---

# Project Structure
```
ids568-milestone4-mwang233
│
├── pipeline.py
├── generate_data.py
├── producer.py
├── consumer.py
│
├── test_data/
│   └── part_0000.parquet
│
├── README.md
├── REPORT.md
├── STREAMING_REPORT.md
├── requirements.txt
└── .gitignore
```
# Installation

Install dependencies:
```
pip install -r requirements.txt
```

# Running the Batch Pipeline

Test dataset:
```
python pipeline.py --input test_data --output test_output
```

Full dataset:

```
python pipeline.py --input data --output output
```

The pipeline performs the following steps:

1. Load Parquet transaction data
2. Create new features
3. Aggregate by customer age
4. Write aggregated results to Parquet

Output columns:

```
customer_age
avg_spent
total_spent
transaction_count
```

# Running the Streaming Pipeline

The streaming pipeline simulates real-time transaction processing.

Run:

```
python producer.py | python consumer.py
```

Data flow:

```
Producer → Consumer → Feature Processing
```

Producer continuously generates transaction records, while the consumer receives the records and computes features.

# Technologies Used

* Python
* Ray Dataset
* PyArrow
* Parquet
* JSON streaming

# Summary
This project demonstrates both **batch data processing** and **streaming data processing** pipelines.
The batch pipeline processes large datasets using distributed computation, while the streaming pipeline simulates real-time data ingestion and processing.

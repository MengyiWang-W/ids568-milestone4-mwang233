# Streaming Pipeline

A simple streaming pipeline was implemented using a producer-consumer architecture.

The goal of this component is to simulate real-time transaction processing and demonstrate how streaming systems process continuous data.

---

# Pipeline Architecture

The streaming pipeline consists of two components:

Producer:
- continuously generates transaction records
- outputs JSON messages to stdout

Consumer:
- reads incoming messages
- performs feature calculations
- aggregates metrics over time windows

Data flow:

Producer → Consumer → Processing

---

# Feature Processing

For each incoming transaction record, the consumer computes two features:

total_price

total_price = amount * quantity

discount_amount

discount_amount = amount * discount_pct

These features match the feature engineering performed in the batch pipeline.

---

# Window-based Processing

To simulate stateful stream processing, the consumer maintains a sliding processing window.

Incoming events are stored in a temporary buffer:

window = []

Records are accumulated for a short time interval (for example 5 seconds).  
When the window interval expires, aggregated metrics are computed.

Example logic:

if time.time() - last_flush > window_size:
compute window metrics

Window statistics may include:

- total transactions in the window
- average transaction value
- total spending in the window

This approach simulates windowed aggregations commonly used in real streaming frameworks such as Kafka Streams or Spark Structured Streaming.

---

# Stateful Logic
The consumer maintains internal state using a window buffer.

This buffer stores recent transaction events until the window interval completes.

State allows the system to compute aggregated metrics across multiple events rather than processing each event independently.

This demonstrates a basic example of **stateful stream processing**.

---

# Handling Late Data

Streaming systems often encounter events that arrive late or out of order.

In this simplified simulation, late events are still processed when they arrive.

In production systems, common strategies include:

- watermarking
- event-time windowing
- buffering delayed events

These techniques ensure that late events can still be incorporated into window calculations without corrupting previous results.

---

# Summary
The streaming pipeline demonstrates the core components of a real-time data processing system:

- event generation
- continuous ingestion
- feature computation
- stateful processing
- window-based aggregation

Although implemented in a simplified form, the architecture reflects the key concepts used in modern streaming systems such as Kafka, Flink, and Spark Streaming.
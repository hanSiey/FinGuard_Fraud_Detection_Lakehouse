# README.md

# 🏦 FinGuard: Real-Time Fraud Detection Lakehouse

> **A modern streaming data engineering project built on the Databricks Lakehouse Platform for real-time financial fraud detection using Apache Kafka, Spark Structured Streaming, Delta Lake, Unity Catalog and Lakeflow.**


# 🏗 Architecture

> Replace the path below with your architecture image.

```markdown
![Architecture](docs/design/lakehouse-pipeline-architecture.png)
```

---

# 🔄 End-to-End Pipeline

> Add the following pipeline image.

```markdown
![Pipeline Flow](docs/design/pipleline-data-flow.png)
```

---

# 📊 Pipeline Flow

```
                    STREAMING SOURCES
        ┌─────────────────────────────────┐
        │ Kafka Credit Card Transactions  │
        │ Fraud Watchlist (JSON Files)    │
        └─────────────────────────────────┘
                     │
                     ▼
        ┌─────────────────────────────────┐
        │ Lakeflow Declarative Pipelines  │
        │ Spark Structured Streaming      │
        └─────────────────────────────────┘
                     │
                     ▼
        ┌─────────────────────────────────┐
        │ Fraud Detection Engine          │
        │ • Stream-Stream Join            │
        │ • Stream-Static Join            │
        │ • Window Aggregations           │
        │ • Fraud Rules                   │
        └─────────────────────────────────┘
                     │
                     ▼
      Bronze (Raw Delta Tables)
                     │
                     ▼
     Silver (Clean & Enriched Data)
                     │
                     ▼
     Gold (Business Ready Data)
                     │
        ┌────────────┴────────────┐
        ▼                         ▼
 Power BI Dashboards      Real-Time Alerts
```

---

# 🧱 Medallion Architecture

## 🥉 Bronze Layer

Purpose

* Raw immutable transaction data
* Streaming ingestion
* Schema evolution
* Audit history

Data Includes

* Kafka transactions
* JSON fraud watchlists
* Raw event metadata

---

## 🥈 Silver Layer

Purpose

Data quality and business transformations.

Includes

* Data cleansing
* Standardization
* Fraud enrichment
* Window aggregations
* Deduplication
* Stream joins

---

## 🥇 Gold Layer

Business-ready analytics.

Includes

* Fraud metrics
* Risk scoring
* Alert tables
* Executive reporting

---

# ⚙ Technology Stack

| Category           | Technology                        |
| ------------------ | --------------------------------- |
| Platform           | Databricks                        |
| Streaming          | Apache Kafka                      |
| Processing         | Apache Spark Structured Streaming |
| Storage            | Delta Lake                        |
| Governance         | Unity Catalog                     |
| Orchestration      | Lakeflow Jobs                     |
| Batch Connectivity | Lakeflow Connect                  |
| Programming        | Python                            |
| Storage Format     | Delta                             |

---

# 🔍 Fraud Detection Logic

The streaming engine continuously evaluates transactions using rules such as:

* Transactions from blocked cards
* Multiple purchases within short windows
* High-value transactions
* Multiple countries within a short time
* Velocity anomalies
* Suspicious merchant behaviour

These rules generate alerts immediately after processing.

---

# 📈 Data Flow

1. Credit card transactions arrive in Kafka.
2. Fraud watchlists are continuously updated from JSON files.
3. Lakeflow Declarative Pipelines ingest both streams.
4. Spark Structured Streaming performs joins and fraud analysis.
5. Raw data lands in Bronze Delta tables.
6. Cleaned and enriched data is written to Silver.
7. Business-ready datasets are published to Gold.
8. Power BI dashboards visualize fraud metrics.
9. Real-time alerts notify fraud investigators.

---


# 📊 Expected Outcomes

This architecture enables:

* Near real-time fraud detection
* Low-latency streaming analytics
* Reliable Delta Lake storage
* Scalable processing
* Centralized governance
* High-quality analytical datasets
* Executive dashboards
* Immediate fraud alerts


## 📜 Conclusion

This project demonstrates how modern streaming data engineering principles can be used to solve real-world financial fraud detection challenges. By combining Apache Kafka, Spark Structured Streaming, Delta Lake, Lakeflow and Unity Catalog within the Databricks Lakehouse Platform, the solution provides scalable, governed and low-latency fraud detection capable of generating actionable insights and alerts in real time.

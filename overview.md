---

## 📌 Overview

Financial institutions process millions of credit card transactions every day across multiple payment channels such as ATMs, POS terminals and online payment gateways. Fraud indicators originate from several continuously changing sources, making traditional batch ETL pipelines incapable of detecting fraudulent activity quickly enough.

This project demonstrates how a **modern Lakehouse architecture** can process streaming transactions, continuously enrich them with fraud intelligence, and generate fraud alerts within seconds using Databricks.

The solution is based on the problem statement below:

* Millions of daily credit card transactions are processed across multiple payment channels.
* Fraud intelligence is continuously updated.
* Traditional batch processing cannot detect fraud quickly enough.
* Fraudulent transactions must be identified within seconds.
* Fraud indicators originate from multiple live sources.

---

# 🎯 Business Problem

Banks continuously receive transactions from:

* 💳 Credit Card Payments
* 🏧 ATM Transactions
* 🛒 Point of Sale (POS)
* 🌐 Online Payment Gateways

Alongside transaction data, fraud intelligence is constantly updated from external watchlists.

The challenge is identifying suspicious transactions **before financial loss occurs**.

Traditional ETL systems:

* Run every few hours
* Cannot process continuously arriving data
* Cannot correlate transactions with live fraud intelligence
* Generate delayed fraud alerts

This project demonstrates a streaming-first architecture capable of detecting fraud in real time.

---

# 🚀 Solution

The solution leverages the Databricks Lakehouse Platform and follows the Medallion Architecture.

Streaming transactions are ingested from Apache Kafka while fraud watchlists are continuously updated from JSON files.

Spark Structured Streaming performs:

* Stream-Stream joins
* Stream-Static joins
* Window-based analytics
* Fraud detection rules

The processed data flows through Bronze, Silver and Gold Delta tables before being consumed by dashboards and real-time notification systems.

---
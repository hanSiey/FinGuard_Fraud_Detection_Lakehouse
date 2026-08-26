# 💳 Real-Time Fraud Detection — Databricks Lakehouse

---

## 📌 Overview

Financial institutions process millions of credit card transactions every day across multiple payment channels, including ATMs, POS terminals, and online payment gateways. Fraud indicators originate from several continuously changing sources, making traditional batch ETL pipelines incapable of detecting fraudulent activity quickly enough.

This project demonstrates how a **modern Lakehouse architecture** can process streaming transactions, continuously enrich them with fraud intelligence, and generate fraud alerts within seconds using **Databricks**.

The solution is based on the following problem statement:

* 💳 Millions of daily credit card transactions are processed across multiple payment channels.
* 🔄 Fraud intelligence is continuously updated.
* ⏱️ Traditional batch processing cannot detect fraud quickly enough.
* 🚨 Fraudulent transactions must be identified within seconds.
* 📡 Fraud indicators originate from multiple live sources.

---

## 🎯 Business Problem

Banks continuously receive transactions from multiple channels:

* 💳 **Credit Card Payments**
* 🏧 **ATM Transactions**
* 🛒 **Point of Sale (POS)**
* 🌐 **Online Payment Gateways**

Alongside transaction data, fraud intelligence is constantly updated from external watchlists.

The key challenge is identifying suspicious transactions **before financial loss occurs**.

### Limitations of Traditional ETL

Traditional ETL systems typically:

* ⏰ Run every few hours or on scheduled intervals
* 📦 Process data in batches rather than continuously
* 🔗 Struggle to correlate transactions with live fraud intelligence
* 🐌 Generate delayed fraud alerts
* ⚠️ Increase the time between fraudulent activity and detection

This project demonstrates a **streaming-first architecture** capable of detecting potentially fraudulent transactions in real time.

---

## 🚀 Solution

The solution leverages the **Databricks Lakehouse Platform** and follows the **Medallion Architecture**.

Streaming transactions are ingested from **Apache Kafka**, while fraud watchlists are continuously updated from **JSON files**.

**Apache Spark Structured Streaming** is used to perform:

* 🔗 Stream-to-Stream joins
* 🔗 Stream-to-Static joins
* 🪟 Window-based analytics
* 🚨 Real-time fraud detection rules
* ⚡ Continuous transaction processing


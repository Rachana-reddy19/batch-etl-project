# Batch ETL Pipeline Project

## 🚀 Overview
This project is a simple batch ETL (Extract, Transform, Load) pipeline built using Python and Pandas. It simulates a real-world data engineering workflow with data ingestion, transformation, validation, and output generation.

---

## 🧱 Architecture

Raw Data (CSV)
   ↓
ETL Processing (Pandas)
   ↓
Data Quality Checks
   ↓
Clean Output Dataset
   ↓
Logging System

---

## ⚙️ Tech Stack
- Python
- Pandas
- Logging
- CSV Data Processing

---

## 📦 Features
- Data extraction from multiple CSV sources
- Data merging and transformation
- Business logic (total price calculation)
- Data quality validation (nulls, duplicates, rules)
- Logging system for observability
- Pipeline runner script (`run_pipeline.py`)

---

## ▶️ How to Run

```bash
python run_pipeline.py
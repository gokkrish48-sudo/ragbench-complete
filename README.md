
# RAGBench — Retrieval Evaluation & Optimization Framework

RAGBench is a production-oriented retrieval benchmarking and optimization framework designed to evaluate and optimize hybrid RAG (Retrieval-Augmented Generation) systems at scale.

This project focuses on retrieval science, ranking quality, latency-cost tradeoffs, and experimental rigor — aligning with large-scale search and ML infrastructure environments.

---

## 🚀 Why RAGBench?

Most RAG systems focus on generation.

RAGBench focuses on:
- Retrieval optimization
- Ranking calibration
- Offline vs online evaluation
- Cost vs quality tradeoffs
- Ablation experimentation

This mirrors real-world ML system design challenges in large-scale search and LLM infrastructure.

---

## 🏗 Architecture Overview

Pipeline:

1. Data Ingestion (Corpus + Query Set)
2. Index Construction (BM25, Dense, Hybrid)
3. Retrieval + Fusion (RRF, Weighted Fusion)
4. Optional Reranking (Cross-Encoder)
5. Evaluation (Precision@K, Recall@K, NDCG, MRR)
6. Latency & Cost Profiling
7. Reporting & Regression Tracking

---

## 📊 Core Features

- Hybrid Retrieval (Sparse + Dense)
- Score Calibration & Fusion
- Cross-Encoder Reranking
- Offline Evaluation Metrics
- Ablation Studies
- Cost-per-Query Modeling
- Latency Profiling (p50/p95/p99)
- Config-Driven Experiments

---

## ⚙️ Quickstart

### 1. Install
```bash
pip install -e .
```

### 2. Run Evaluation
```bash
ragbench eval --config configs/default.yaml
```

### 3. Run Fusion Sweep
```bash
ragbench sweep fusion --config configs/default.yaml
```

---

## 📈 Example Metrics Output

| Strategy | Precision@5 | NDCG@10 | p99 Latency (ms) | Cost/Query ($) |
|-----------|-------------|----------|------------------|----------------|
| BM25      | 0.62        | 0.68     | 12               | 0.0001         |
| Dense     | 0.71        | 0.76     | 25               | 0.0008         |
| Hybrid    | 0.79        | 0.83     | 32               | 0.0009         |
| Hybrid + Rerank | 0.86 | 0.89     | 58               | 0.0023         |

---

## 🧠 Design Philosophy

- Metrics-first engineering
- Reproducible experiments
- Config-driven architecture
- Explicit tradeoff modeling
- Production-style evaluation discipline

---

## 📂 Repository Structure

- `src/` — Core framework
- `configs/` — Experiment configurations
- `docs/` — Architecture & evaluation documentation
- `tests/` — Unit tests
- `scripts/` — Helper scripts

---

## 🏆 What This Demonstrates

- Retrieval system design
- Ranking optimization
- Experimental rigor
- Latency-cost-quality tradeoff analysis
- Production ML system thinking

---

## 📜 License
MIT

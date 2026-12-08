# Hi, I'm Andrey Sakovich (`MonoBear123`)

**Data Scientist / ML Engineer Intern** · 3rd-year B.Sc. student in *AI Algorithms* at **Ural Federal University (UrFU, IRIT-RTF)** · Ekaterinburg (Remote / Hybrid)

[![Telegram](https://img.shields.io/badge/Telegram-@MONOBEARW-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://t.me/MONOBEARW)
[![Email](https://img.shields.io/badge/Email-sakovic001%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:sakovic001@gmail.com)

---

### Focus Areas

- **Tabular ML & Learning to Rank**: GBDT ensembles (`LightGBM`, `CatBoost`, `XGBoost`), feature engineering at scale (`Polars`), neural rankers (`PyTorch`), temporal validation & statistical significance testing.
- **LLM, RAG & AI Agents**: stateful multi-step orchestration (`LangGraph`), hybrid retrieval (`Qdrant` dense + sparse RRF), structural chunking & deduplication, prompt-injection & PII/OTP guardrails.
- **MLOps & Backend Engineering**: `MLflow`, `Apache Airflow`, `Celery` + `Redis`, `FastAPI`, `Go` microservices (`gRPC` / `Protocol Buffers`), `PostgreSQL`, `Docker Compose`.

---

### Featured Projects

| Project | Role & Stack | Key Highlights |
|---|---|---|
| [**Avito ML Cup 2026 — Personal Feed Ranking**](https://github.com/k0luchiy/AvitoMLHack) | Top-1 contributor (191 commits)<br>`LightGBM` `CatBoostRanker` `PyTorch` `MLflow` | Team Public LB **NDCG 0.38272** vs **0.3461** baseline (**+10.6%**). Personal 4-GBDT ensemble reached **val NDCG 0.37939** (`95% CI [+0.00059; +0.00385]`); co-visitation features on 7.95M rows & 136 features reached **0.37711**. |
| [**Motiv — AI Support Agent (`ENIGMA HACK`)**](https://github.com/MonoBear123/motiv-agent) | Author<br>`LangGraph` `Qdrant` `FastAPI` `Guardrails` | Hexagonal support agent with `Qdrant` hybrid search (`dense` + `sparse` RRF + Blue-Green alias sync), `prompt injection` input filter, `OTP` masking output guardrail, and SQLite WAL transactional state machine. Also see [intent classification pipeline](https://github.com/MonoBear123/enigma-motiv-intents). |
| [**Sber × UrFU — AI Social Support Assistant**](https://github.com/XQwart/ai-social-support-assistant) | Core contributor<br>`RAG` `Qdrant` `GigaChat` `Celery` `Redis` | Built RAG pipeline from scratch (`tiktoken` 1024/100 chunking, SHA-256 deduplication, LLM synthetic-question augmentation, region filtering) + automated KB sync. Team result: **Q = 0.92** (threshold 0.90), 0 critical errors on 78 queries, 94% with sources. |
| [**UrFU × Kaspersky Lab — PC Health SNN Monitor**](https://github.com/XQwart/pc-health-snn-monitor) | Contributor<br>`Python` `SNN (KNP)` `FastAPI` | Offline PC telemetry monitoring and minute-ahead CPU overheat prediction MVP combining Spiking Neural Networks and classic ML baselines with calibration & incident logging. |
| [**Stock Predictor — Microservice Architecture**](https://github.com/MonoBear123/Predictor) | Author<br>`Go` `gRPC` `Protobuf` `Keras (LSTM)` `PostgreSQL` | Go Auth & Echo API Gateway + Python 4-layer `LSTM` forecasting MOEX hourly quotes, wired via `gRPC` and `Docker Compose`. |
| [**Airflow & MLOps Pipelines**](https://github.com/MonoBear123/cars_airflow_pipeline) | Author<br>`Airflow 3` `Polars` `MLflow` `scikit-learn` | Containerized ETL with custom `CarsHook` & Flask API (`cars_airflow_pipeline`), plus a movie revenue training DAG with `GridSearchCV` & `MLflow` tracking ([`airflow_pipline`](https://github.com/MonoBear123/airflow_pipline)). |

---

### Tech Stack

- **ML / Data Science:** `Python` · `pandas` · `Polars` · `NumPy` · `SciPy` · `scikit-learn` · `LightGBM` · `CatBoost` · `XGBoost` · `PyTorch` · `Optuna` · `Learning to Rank` · `Blending`
- **LLM / RAG / Agents:** `LangGraph` · `LangChain` · `GigaChat` · `Qdrant` · `Embeddings` · `Chunking` · `Semantic Search` · `Guardrails`
- **MLOps & Data:** `MLflow` · `Apache Airflow` · `Celery` · `Celery Beat` · `Redis`
- **Backend & Infra:** `Go` · `FastAPI` · `gRPC` · `Protocol Buffers` · `SQL` · `PostgreSQL` · `Docker` · `Docker Compose` · `Git` · `Linux`

# MonoBear123

<img align="right" src="koi/pond.gif" width="175" alt="GitHub Koi Pond" />

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/role-dark.svg" />
    <img src="assets/role-light.svg" height="50" alt="Data Scientist / ML Engineer" />
  </picture>
</p>

<p><br /><br /><br /></p>

<p>
  <a href="https://t.me/MONOBEARW"><img src="https://img.shields.io/badge/Telegram-@MONOBEARW-161b22?style=flat-square&labelColor=0d1117&logo=telegram&logoColor=8b949e" alt="Telegram" /></a>
  <a href="mailto:sakovic001@gmail.com"><img src="https://img.shields.io/badge/Email-sakovic001%40gmail.com-161b22?style=flat-square&labelColor=0d1117&logo=gmail&logoColor=8b949e" alt="Email" /></a><br clear="right" />
</p>

---

<h3 align="center">Stack</h3>

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,pytorch,sklearn,fastapi,go,postgres,redis,docker,git,linux" alt="Python, PyTorch, scikit-learn, FastAPI, Go, PostgreSQL, Redis, Docker, Git, Linux" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/LightGBM-161b22?style=for-the-badge" alt="LightGBM" />
  <img src="https://img.shields.io/badge/CatBoost-161b22?style=for-the-badge" alt="CatBoost" />
  <img src="https://img.shields.io/badge/XGBoost-161b22?style=for-the-badge" alt="XGBoost" />
  <img src="https://img.shields.io/badge/Optuna-161b22?style=for-the-badge" alt="Optuna" />
  <img src="https://img.shields.io/badge/pandas-161b22?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/Polars-161b22?style=for-the-badge&logo=polars&logoColor=white" alt="Polars" />
  <img src="https://img.shields.io/badge/NumPy-161b22?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/SciPy-161b22?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy" />
  <img src="https://img.shields.io/badge/LangChain-161b22?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-161b22?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/Qdrant-161b22?style=for-the-badge&logo=qdrant&logoColor=white" alt="Qdrant" />
  <img src="https://img.shields.io/badge/MLflow-161b22?style=for-the-badge&logo=mlflow&logoColor=white" alt="MLflow" />
  <img src="https://img.shields.io/badge/Airflow-161b22?style=for-the-badge&logo=apacheairflow&logoColor=white" alt="Apache Airflow" />
  <img src="https://img.shields.io/badge/Celery-161b22?style=for-the-badge&logo=celery&logoColor=white" alt="Celery" />
  <img src="https://img.shields.io/badge/gRPC-161b22?style=for-the-badge&logo=grpc&logoColor=white" alt="gRPC" />
</p>

### Featured Projects

| Project | Stack | Key Highlights |
|---|---|---|
| [**Avito ML Cup 2026 — Personal Feed Ranking**](https://github.com/k0luchiy/AvitoMLHack) | `LightGBM` `CatBoostRanker` `PyTorch` `MLflow` | Team Public LB **NDCG 0.38272** vs **0.3461** baseline (**+10.6%**). Personal 4-GBDT ensemble reached **val NDCG 0.37939** (`95% CI [+0.00059; +0.00385]`); co-visitation features on 7.95M rows & 136 features reached **0.37711**. |
| [**Motiv — AI Support Agent (`ENIGMA HACK`)**](https://github.com/MonoBear123/motiv-agent) | `LangGraph` `Qdrant` `FastAPI` `Guardrails` | Hexagonal support agent with `Qdrant` hybrid search (`dense` + `sparse` RRF + Blue-Green alias sync), `prompt injection` input filter, `OTP` masking output guardrail, and SQLite WAL transactional state machine. Also see [intent classification pipeline](https://github.com/MonoBear123/enigma-motiv-intents). |
| [**Sber × UrFU — AI Social Support Assistant**](https://github.com/XQwart/ai-social-support-assistant) | `RAG` `Qdrant` `GigaChat` `Celery` `Redis` | Built RAG pipeline from scratch (`tiktoken` 1024/100 chunking, SHA-256 deduplication, LLM synthetic-question augmentation, region filtering) + automated KB sync. Team result: **Q = 0.92** (threshold 0.90), 0 critical errors on 78 queries, 94% with sources. |
| [**UrFU × Kaspersky Lab — PC Health SNN Monitor**](https://github.com/XQwart/pc-health-snn-monitor) | `Python` `SNN (KNP)` `FastAPI` | Offline PC telemetry monitoring and minute-ahead CPU overheat prediction MVP combining Spiking Neural Networks and classic ML baselines with calibration & incident logging. |
| [**Stock Predictor — Microservice Architecture**](https://github.com/MonoBear123/Predictor) | `Go` `gRPC` `Protobuf` `Keras (LSTM)` `PostgreSQL` | Go Auth & Echo API Gateway + Python 4-layer `LSTM` forecasting MOEX hourly quotes, wired via `gRPC` and `Docker Compose`. |
| [**Airflow & MLOps Pipelines**](https://github.com/MonoBear123/cars_airflow_pipeline) | `Airflow 3` `Polars` `MLflow` `scikit-learn` | Containerized ETL with custom `CarsHook` & Flask API (`cars_airflow_pipeline`), plus a movie revenue training DAG with `GridSearchCV` & `MLflow` tracking ([`airflow_pipline`](https://github.com/MonoBear123/airflow_pipline)). |

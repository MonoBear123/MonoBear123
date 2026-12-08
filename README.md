<h1 align="center">MonoBear123</h1>

<p align="center">
  <b>Data Scientist / ML Engineer</b>
</p>

<p align="center">
  <a href="https://t.me/MONOBEARW"><img src="https://img.shields.io/badge/Telegram-@MONOBEARW-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram" /></a>
  <a href="mailto:sakovic001@gmail.com"><img src="https://img.shields.io/badge/Email-sakovic001%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

### Stack

<p>
  <img src="https://skillicons.dev/icons?i=py,pytorch,sklearn,fastapi,go,postgres,redis,docker,git,linux" alt="Python, PyTorch, scikit-learn, FastAPI, Go, PostgreSQL, Redis, Docker, Git, Linux" />
</p>

<p>
  <img src="https://img.shields.io/badge/LightGBM-02569B?style=for-the-badge" alt="LightGBM" />
  <img src="https://img.shields.io/badge/CatBoost-FFCC00?style=for-the-badge&logoColor=black" alt="CatBoost" />
  <img src="https://img.shields.io/badge/XGBoost-EB4D28?style=for-the-badge" alt="XGBoost" />
  <img src="https://img.shields.io/badge/Optuna-4C72B0?style=for-the-badge" alt="Optuna" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/Polars-CD792C?style=for-the-badge&logo=polars&logoColor=white" alt="Polars" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/Qdrant-DC244C?style=for-the-badge&logo=qdrant&logoColor=white" alt="Qdrant" />
  <img src="https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white" alt="MLflow" />
  <img src="https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white" alt="Apache Airflow" />
  <img src="https://img.shields.io/badge/Celery-37814A?style=for-the-badge&logo=celery&logoColor=white" alt="Celery" />
  <img src="https://img.shields.io/badge/gRPC-244C5A?style=for-the-badge&logo=grpc&logoColor=white" alt="gRPC" />
</p>

### Projects

#### Competitions & Applied AI

- [**Avito ML Cup 2026 — Personal Feed Ranking**](https://github.com/k0luchiy/AvitoMLHack) · `LightGBM` `CatBoostRanker` `PyTorch` `MLflow`
  - **0.38272 Public LB NDCG** vs `0.3461` baseline (`+10.6%`), top-1 contributor (191 commits)
  - Built 4-GBDT ensembles (**0.37939 val NDCG**, `95% CI [+0.00059; +0.00385]`), co-visitation features on 7.95M rows & 136 features, z-score blending, and paired bootstrap validation
- [**Motiv — AI Support Agent (ENIGMA HACK)**](https://github.com/MonoBear123/motiv-agent) · *[Intent Classifier](https://github.com/MonoBear123/enigma-motiv-intents)* · `LangGraph` `Qdrant` `FastAPI` `Guardrails`
  - Hexagonal support agent with `Qdrant` hybrid RAG (`dense` + `sparse` RRF + Blue-Green alias sync), `prompt injection` & `OTP` masking guardrails, and SQLite WAL transactional state machine
- [**Sber × UrFU — AI Social Support Assistant**](https://github.com/XQwart/ai-social-support-assistant) · `Qdrant` `GigaChat` `Celery` `Redis`
  - **Q = 0.92** (threshold `0.90`), 0 critical errors on 78 test queries, 94% answers with source links
  - Built the RAG pipeline from scratch (`tiktoken` 1024/100 chunking, SHA-256 deduplication, LLM synthetic-question augmentation, region filtering) and Celery/Redis KB sync
- [**UrFU × Kaspersky Lab — PC Health SNN Monitor**](https://github.com/XQwart/pc-health-snn-monitor) · `Python` `SNN (KNP)` `FastAPI`
  - Offline PC telemetry monitor and minute-ahead CPU overheat prediction MVP; contributed overheat detector, calibration, and incident log

#### Engineering & MLOps

- [**Stock Predictor**](https://github.com/MonoBear123/Predictor) · `Go` `gRPC` `Protobuf` `Keras (LSTM)` `PostgreSQL` `Docker`
  - Microservice MOEX forecasting system: Go Auth & Echo API Gateway + Python 4-layer LSTM over gRPC
- [**Airflow Data & ML Pipelines**](https://github.com/MonoBear123/cars_airflow_pipeline) · *[Movies ML](https://github.com/MonoBear123/airflow_pipline)* · `Airflow 3` `Polars` `MLflow` `scikit-learn`
  - Containerized ETL with custom HTTP hook & Flask API, plus movie revenue training DAG with `GridSearchCV` and `MLflow` tracking

### Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=MonoBear123&theme=github-dark-blue&hide_border=true&background=0D111700" />
    <img src="https://streak-stats.demolab.com/?user=MonoBear123&theme=default&hide_border=true&background=FFFFFF00" alt="GitHub streak" />
  </picture>
</p>

<p align="center">
  <img src="koi/koi.gif" width="256" alt="My GitHub Koi" />
</p>

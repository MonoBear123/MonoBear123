<h1 align="center">MonoBear123</h1>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com/?font=JetBrains+Mono&weight=500&size=20&duration=3200&pause=1000&color=58A6FF&center=true&vCenter=true&width=520&lines=Data+Scientist+%2F+ML+Engineer;Tabular+ML%2C+RAG+%26+LLM+Agents;MLOps+%26+Backend+Engineering" alt="Data Scientist / ML Engineer. Tabular ML, RAG & LLM Agents. MLOps & Backend Engineering" />
</p>

<p align="center">
  <a href="https://t.me/MONOBEARW"><img src="https://img.shields.io/badge/Telegram-@MONOBEARW-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram" /></a>
  <a href="mailto:sakovic001@gmail.com"><img src="https://img.shields.io/badge/Email-sakovic001%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

I work on machine learning and data systems: from tabular ranking ensembles and feature engineering to RAG pipelines and stateful LLM agents with guardrails. I also build the engineering layer around models — Airflow and Celery pipelines, MLflow experiment tracking, and Go/FastAPI services.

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

| Project | What it is | Stack |
|---------|------------|-------|
| [**AvitoMLHack**](https://github.com/k0luchiy/AvitoMLHack) | Personal feed ranking for Avito ML Cup 2026 (`0.38272` Public LB NDCG vs `0.3461` baseline, `+10.6%`). Top-1 contributor (191 commits): 4-GBDT ensembles, co-visitation features (7.95M rows, 136 features), z-score blending, paired bootstrap, and MLflow tracking | Python, LightGBM, CatBoost, PyTorch, MLflow |
| [**motiv-agent**](https://github.com/MonoBear123/motiv-agent) | Prototype AI support agent for Motiv (ENIGMA HACK) with hexagonal architecture, LangGraph state machine, Qdrant hybrid RAG (`dense` + `sparse` RRF + Blue-Green sync), prompt-injection and OTP-masking guardrails, plus SQLite WAL transactional operations | Python, LangGraph, Qdrant, FastAPI |
| [**ai-social-support-assistant**](https://github.com/XQwart/ai-social-support-assistant) | RAG assistant for Russian social support measures (`Q = 0.92`, threshold `0.90`, 0 critical errors on 78 test queries, 94% cited answers). Built the RAG pipeline from scratch (`tiktoken` chunking, SHA-256 dedup, LLM query augmentation, Qdrant region filtering) and Celery/Redis KB sync | Python, Qdrant, GigaChat, Celery, Redis |
| [**pc-health-snn-monitor**](https://github.com/XQwart/pc-health-snn-monitor) | Offline PC telemetry monitor and minute-ahead CPU overheat prediction MVP (UrFU × Kaspersky Lab) using Spiking Neural Networks and classic ML baselines; contributed overheat detector, calibration, and incident log | Python, SNN (KNP), FastAPI |
| [**enigma-motiv-intents**](https://github.com/MonoBear123/enigma-motiv-intents) | Dual-LLM support message intent and next-action classification pipeline with rule-based audit and schema validation | Python, LLM, pytest |
| [**Predictor**](https://github.com/MonoBear123/Predictor) | Microservice MOEX stock forecasting app: Go Auth & Echo API Gateway + Python 4-layer LSTM (`Keras`/`TensorFlow`) connected over gRPC/Protobuf | Go, Python, gRPC, Keras, PostgreSQL |
| [**cars_airflow_pipeline**](https://github.com/MonoBear123/cars_airflow_pipeline) | Containerized Apache Airflow 3 (`CeleryExecutor`) ETL with custom HTTP hook, Flask API, Polars deduplication, and One-Hot Encoding (plus [`airflow_pipline`](https://github.com/MonoBear123/airflow_pipline) with `MLflow` & `GridSearchCV`) | Airflow, Polars, MLflow, Docker |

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

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MonoBear123/MonoBear123/output/snake-dark.svg" />
    <img src="https://raw.githubusercontent.com/MonoBear123/MonoBear123/output/snake.svg" alt="Contribution graph eaten by a snake" />
  </picture>
</p>

# openrouter-daily-tracker
OpenRouter AI Models Tracker

An automated end-to-end data pipeline and interactive Power BI dashboard that tracks daily Large Language Model (LLM) availability, provider market share, and token pricing across the OpenRouter API.

Overview

* Automated Data Ingestion: A Python script (fetch_model.py) queries the OpenRouter API daily via GitHub Actions (.github/workflows/daily_snapshot.yml) and appends historical snapshots to openrouter_models_history.csv.
* Cloud BI & Scheduled Refresh: Connected directly to the raw GitHub CSV via Power BI Web API with Daily Scheduled Refresh configured in the Power BI Service—zero manual intervention or on-premises gateway required.
* Interactive Analytics: Tracks 470+ active models, free model availability, average prompt pricing ($/1M tokens), and Top AI providers with dynamic filtering.

Tech Stack

* Data Extraction & Automation: Python (requests, pandas), GitHub Actions (CRON workflow)
* Data Modeling & Visualization: Power BI Desktop, Power Query (M), DAX, Power BI Service
* Storage: GitHub Repository (CSV historical log)

Key DAX Measures & Transformations

* Model Provider Extraction: Parsed provider namespaces (e.g., openai, anthropic, google, meta-llama) directly from model IDs.
* Active Models: Distinct count of active models across snapshots.
* Free Models: Filtered count of zero-cost models (prompt_price = 0).
* Avg Prompt Price ($/1M): Average input token cost across paid models (prompt_price > 0) normalized per 1M tokens.

Dashboard Highlights

* Executive KPI Cards: Instant view of total active models (472), free models (17), and average paid prompt price ($1.57 / 1M).
* Provider Market Share (Donut & Bar Charts): Breakdown of Top 5 and Top 20 AI providers by active and free model counts.
* Interactive Slicer: Filter all metrics dynamically by Model Provider.
(Tip: Upload your exported dashboard screenshot here as dashboard_preview.png and embed it using ![Dashboard Preview](dashboard_preview.png))

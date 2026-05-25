# Sleek Streamlit Dashboard

A modern, sleek Streamlit dashboard featuring a clock/timer module, a persistent 3-item daily checklist, and a weather forecast module with API rate-limiting optimized for Indian locations.

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed on your system for fast package management.

## Setup & Execution

1. **Navigate to the project directory** (where `pyproject.toml` is located).

2. **Run the dashboard application**:
   ```bash
   uv run streamlit run app.py
   ```
   *Note: `uv` will automatically create the virtual environment, install the required dependencies (`streamlit`, `requests`, `ratelimit`, `geopy`), and launch the app.*

3. **View the Dashboard**:
   Open your browser and navigate to the Local URL provided in the terminal (typically `http://localhost:8501`).

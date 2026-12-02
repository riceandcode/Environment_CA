# EcoLab — Waste Audit

A small Streamlit educational dashboard for recording waste weights and visualizing category shares. Enter your own measurements; no external dataset or environmental impact estimates are implied.

## Run locally

With uv installed and a compatible Python version:

```bash
uv sync
uv run streamlit run streamlit_app.py
```

## Manual checks

Try all zero values, one nonzero category, and several categories. The displayed total should equal the sum of inputs and category shares should add to approximately 100% (rounding may apply).

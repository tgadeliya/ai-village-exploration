# CLAUDE.md

Exploratory research repo: looking through AI Village traces (AI Digest, HF dataset `aidigestorg/ai-village`) for interesting or potentially unsafe agent behavior. Additionally, as a side project testing of different LLM monitors for 

This is research code, not a product. Correct, reproducible numbers matter more than polished abstractions.

## Layout

```
src/aiv/          # importable package: loading, cleaning, features, monitors
scripts/          # one-off CLI scripts (download, build derived tables)
notebooks/        # exploration; numbered, e.g. 01_action_mix.ipynb
data/raw/         # HF downloads — gitignored, never commit
data/derived/     # parquet outputs of scripts — gitignored
reports/          # short markdown write-ups of findings (committed)
tests/            # pytest; small fixtures only, no real data
log/              # research notes and plans
```

## Commands

```bash
uv sync                          # install deps
uv run python scripts/download.py --tables small   # small tables + SCHEMA.md
uv run pytest                    # tests
uv run ruff check . && uv run ruff format .
```

The dataset is gated: use `HF_API_KEY` in `.env` (gitignored). Never print or commit it.


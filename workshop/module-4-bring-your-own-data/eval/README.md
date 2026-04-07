# Module 4 Eval: Semantic Layer vs Baseline Text2SQL

Measures the accuracy improvement of the semantic graph approach over a raw LLM + schema dump baseline, using 100 golden questions against the `ai-field-alex-g.github` BigQuery dataset.

## Files

| File | Description |
|------|-------------|
| `github_eval_set.csv` | 100 golden questions with expected tables and SQL |
| `github_eval_set_workshop.csv` | 30-question subset for workshop use (10 easy / 10 medium / 10 hard) |
| `github_eval_runner.ipynb` | Notebook that runs both approaches and compares results |
| `eval_results.csv` | Generated after running — raw results per question |
| `eval_report.md` | Generated after running — summary report |

## Prerequisites

1. **Module 4 notebook completed** — the Neo4j graph must be built with the GitHub dataset (`github_byod_lab.ipynb`)
2. **`.env` file** in the `module-4-bring-your-own-data/` directory with all variables set (same `.env` used by the main notebook)
3. **`OPENAI_API_KEY`** — used for both embeddings and SQL generation (gpt-5.4)

## Setup

No additional dependencies beyond what Module 4 already requires. Confirm your `.env` has:

```bash
GCP_PROJECT_ID=ai-field-alex-g
BIGQUERY_DATASET_ID=github
NEO4J_URI=...
NEO4J_USERNAME=...
NEO4J_PASSWORD=...
NEO4J_DATABASE=neo4j
OPENAI_API_KEY=...
```

## How to run

Open `github_eval_runner.ipynb` and run all cells top to bottom. To use the shorter workshop version, change the eval CSV path in Cell 2 to `github_eval_set_workshop.csv`.

| Cell | What it does |
|------|-------------|
| 1 | Setup — imports, loads `.env` |
| 2 | Load `github_eval_set.csv` (or `github_eval_set_workshop.csv` for the 30-question version) |
| 3 | Build baseline schema dump + semantic search function |
| 4 | Define SQL generation functions (both approaches) |
| 5 | Define evaluation helpers (table extraction, BigQuery execution) |
| 6 | **Run the eval** — processes all 100 questions, saves `eval_results.csv` incrementally |
| 7 | Results summary — accuracy tables by difficulty and category |
| 8 | Save `eval_report.md` |

Cell 6 saves a checkpoint every 5 questions so you can stop and resume without losing progress.

**Expected runtime:** ~15–20 minutes for all 100 questions (200 LLM calls + 100 embedding calls). The 30-question workshop version runs in ~5–6 minutes.

## Metrics

- **Table selection accuracy** — did the generated SQL reference the correct tables?
- **Execution success rate** — did the SQL run in BigQuery without errors?

Results are broken down by:
- Difficulty: `easy` / `medium` / `hard`
- Category: `aggregation`, `filter`, `join`, `nested_struct`, `multi_join`, `business_language`, `time_filter`, `existence`

## Eval set breakdown

| Difficulty | Count | Description |
|------------|-------|-------------|
| Easy | 33 | Single table queries — straightforward column mapping |
| Medium | 33 | 2-table joins using `repo_name` as the join key |
| Hard | 34 | STRUCT field access (`author.name`, `license.key`), 3-table joins, ambiguous business language |

The categories where the semantic layer shows the largest improvement over baseline are `nested_struct` and `business_language` — where raw LLMs tend to hallucinate column names or pick the wrong table.

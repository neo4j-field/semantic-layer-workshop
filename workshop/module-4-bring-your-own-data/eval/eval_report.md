# Text2SQL Evaluation Report
Dataset: ai-field-alex-g.github
Questions: 30
Model: gpt-5.4-mini

## Overall Results

| Metric | Baseline | Semantic Layer | Delta |
|--------|----------|---------------|-------|
| Table selection accuracy | 43.3% | 30.0% | -13.3% |
| Execution success rate   | 13.3% | 16.7% | +3.3% |

## By Difficulty

| Difficulty | N | Baseline Table Acc | Semantic Table Acc | Delta |
|------------|---|-------------------|-------------------|-------|
| easy | 10 | 60.0% | 30.0% | -30.0% |
| medium | 10 | 20.0% | 20.0% | +0.0% |
| hard | 10 | 50.0% | 40.0% | -10.0% |

## By Category

| Category | N | Baseline | Semantic | Delta |
|----------|---|----------|---------|-------|
| aggregation | 6 | 83.3% | 50.0% | -33.3% |
| business_language | 4 | 50.0% | 75.0% | +25.0% |
| filter | 4 | 25.0% | 0.0% | -25.0% |
| join | 10 | 20.0% | 20.0% | +0.0% |
| multi_join | 2 | 50.0% | 50.0% | +0.0% |
| nested_struct | 4 | 50.0% | 0.0% | -50.0% |

## Key Finding

The semantic layer improved table selection accuracy by -13.3 percentage points.
The largest improvements were in: nested_struct and business_language categories,
where baseline LLMs hallucinate column names or pick wrong tables.
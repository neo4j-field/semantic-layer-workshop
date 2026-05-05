# Environment Setup

Follow these steps to configure your environment before the workshop. Complete [`prerequisites.md`](prerequisites.md) first.

---

## Step 1: Install Dependencies

```bash
uv sync
```

---

## Step 2: Configure Environment Variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

Open `.env` and set each variable:

```bash
# GCP project for BigQuery
GCP_PROJECT_ID=your-gcp-project-id

# BigQuery dataset ID (pre-loaded ACME Corp sample dataset)
BIGQUERY_DATASET_ID=acme_corp

# Neo4j connection — AuraDB: neo4j+s://xxxxxxxx.databases.neo4j.io
#                   Desktop:  neo4j://localhost:7687
NEO4J_URI=neo4j+s://YOUR_AURA_INSTANCE.databases.neo4j.io
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=YOUR_PASSWORD
NEO4J_DATABASE=neo4j

# OpenAI API key (used for embeddings and the LLM agent)
OPENAI_API_KEY=sk-...your-key-here...
```

---

## Troubleshooting

See [`../reference/troubleshooting.md`](../reference/troubleshooting.md) for common errors and fixes.

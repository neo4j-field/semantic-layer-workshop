# Environment Setup

**Audience:** SE + technical participants
**Time needed:** ~20 minutes

Follow these steps to get a running Text2SQL agent before the workshop. You must complete [`prerequisites.md`](prerequisites.md) first.

---

## Step 1: Install Dependencies

Install all dependencies with `uv`:

```bash
uv sync
```

---

## Step 3: Configure Environment Variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

Open `.env` and set each variable:

```bash
# --- Neo4j ---
# AuraDB: neo4j+s://xxxxxxxx.databases.neo4j.io
# Desktop: neo4j://localhost:7687
NEO4J_URI=neo4j+s://YOUR_AURA_INSTANCE.databases.neo4j.io

NEO4J_USERNAME=neo4j          # Default for both AuraDB and Desktop
NEO4J_PASSWORD=YOUR_PASSWORD  # Saved from AuraDB creation, or set in Desktop

# The database name — use "neo4j" unless you created a custom database
NEO4J_DATABASE=neo4j

# --- GCP ---
GCP_PROJECT_ID=your-gcp-project-id       # e.g., "my-project-123"
GCP_PROJECT_NUMBER=123456789012           # Numeric project number (needed for Dataplex only)

# --- BigQuery ---
BIGQUERY_DATASET_ID=demo_ecommerce
BIGQUERY_LOCATION=us  

# --- Dataplex (skip if not using Dataplex) ---
DATAPLEX_LOCATION=us
DATAPLEX_GLOSSARY_ID=your-glossary-id

# --- OpenAI ---
OPENAI_API_KEY=sk-...your-key-here...
```

**Find your GCP Project Number:**
```bash
gcloud projects describe <YOUR_PROJECT_ID> --format="value(projectNumber)"
```

---

## Troubleshooting

See [`../reference/troubleshooting.md`](../reference/troubleshooting.md) for common errors and fixes.

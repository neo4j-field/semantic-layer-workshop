# Prerequisites

**Complete these at least 1 week before the workshop.**

This workshop requires access to GCP (BigQuery + optional Dataplex), Neo4j, and OpenAI. All services have free tiers sufficient for the workshop.

---

## 1. GCP Requirements

### Project & BigQuery

- A GCP project with billing enabled (BigQuery free tier is sufficient for the sample dataset)
- The BigQuery API enabled in your project:
  ```bash
  gcloud services enable bigquery.googleapis.com --project=YOUR_PROJECT_ID
  ```
- Project Owner or Editor role (or at minimum: BigQuery Data Editor + BigQuery Job User)

### Application Default Credentials (ADC)

The workshop uses ADC for both BigQuery access and the BigQuery MCP server. Run:

```bash
gcloud auth application-default login
```

This opens a browser window — authenticate with the account that has BigQuery access.

Verify it worked:
```bash
gcloud auth application-default print-access-token
```
You should see a token string (not an error).

### BigQuery MCP Server

The agent uses the official BigQuery remote MCP server. Enable it for your project:

```bash
gcloud beta services mcp enable bigquery.googleapis.com --project=YOUR_PROJECT_ID
```

Test that it's reachable (replace `YOUR_PROJECT_ID` and `YOUR_DATASET_ID`):
```bash
curl -k \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
      "name": "execute_sql",
      "arguments": {
        "projectId": "YOUR_PROJECT_ID",
        "query": "SELECT 1 AS test"
      }
    }
  }' \
  https://bigquery.googleapis.com/mcp
```

Expected response: a JSON result containing `{"test": 1}`.

---

## 2. Neo4j

### Option A: AuraDB Free Tier (Recommended)

1. Sign up at [neo4j.com/cloud/aura](https://neo4j.com/cloud/aura/)
2. Create a **Free** instance (no credit card required)
3. Note the connection URI (format: `neo4j+s://xxxxxxxx.databases.neo4j.io`), username (`neo4j`), and the password shown at creation time
4. **Save the password immediately** — AuraDB only shows it once

### Option B: Neo4j Desktop (Local)

1. Download from [neo4j.com/download](https://neo4j.com/download/)
2. Create a new project and local DBMS
3. Start the DBMS; note URI (`bolt://localhost:7687`), username (`neo4j`), password

**Required version:** Neo4j 5.x or higher (for vector index support). AuraDB free tier uses Neo4j 5 by default.

---

## 3. OpenAI API Key

- Create or log in to an account at [platform.openai.com](https://platform.openai.com)
- Generate an API key: Settings → API Keys → Create new secret key
- Ensure the key has access to:
  - `text-embedding-3-small` (embeddings)
  - `gpt-4o-mini` (agent LLM)

**Estimated token cost for the workshop:** ~$0.50 total (embeddings are cheap; gpt-4o-mini is ~$0.15/1M tokens).

---

## 4. Python Environment

- **Python 3.12 or higher** — check with `python3 --version`
- **uv** package manager — install with:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
  Verify: `uv --version`

---

## 5. Pre-Workshop Smoke Test

Run this checklist the day before the workshop:

- [ ] `gcloud auth application-default print-access-token` returns a token
- [ ] BigQuery MCP curl test (above) returns a valid JSON response
- [ ] Neo4j Browser opens and you can log in at your AuraDB/Desktop URI
- [ ] `cd text2sql-template && make install` completes without errors
- [ ] `make load-ecommerce-dataset` completes (creates tables in BigQuery)
- [ ] `make create-graph` completes (loads metadata into Neo4j)
- [ ] `make agent` starts, and "What are the total sales by product category?" returns a valid result
- [ ] Neo4j Browser shows nodes when you run `MATCH (n) RETURN n LIMIT 50`

If any step fails, see [`../reference/troubleshooting.md`](../reference/troubleshooting.md).

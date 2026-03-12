# Environment Setup

**Audience:** SE + technical participants
**Time needed:** ~20 minutes

Follow these steps to get a running Text2SQL agent before the workshop. You must complete [`prerequisites.md`](prerequisites.md) first.

---

## Step 1: Get the Code

Copy the `text2sql-template/` directory to a working location (or use it in place):

```bash
# If working from the repo root:
cd text2sql-template/
```

All subsequent commands run from inside `text2sql-template/`.

---

## Step 2: Install Dependencies

Install all dependency groups:

```bash
make install
```

This runs `uv sync --all-groups` and installs:
- `metadata-graph`: BigQuery ETL, Neo4j driver, OpenAI, Pydantic
- `mcp-server`: FastMCP, MCP protocol libraries
- `agent`: LangChain, LangGraph, langchain-mcp-adapters
- `dev`: Jupyter kernel (for notebooks)

Expected output: `Resolved N packages` followed by `Installed N packages`. Should take 30–60 seconds.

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
# Desktop: bolt://localhost:7687
NEO4J_URI=neo4j+s://YOUR_AURA_INSTANCE.databases.neo4j.io

NEO4J_USERNAME=neo4j          # Default for both AuraDB and Desktop
NEO4J_PASSWORD=YOUR_PASSWORD  # Saved from AuraDB creation, or set in Desktop

# The database name — use "neo4j" unless you created a custom database
NEO4J_DATABASE=neo4j

# --- GCP ---
GCP_PROJECT_ID=your-gcp-project-id       # e.g., "my-project-123"
GCP_PROJECT_NUMBER=123456789012           # Numeric project number (needed for Dataplex only)

# --- BigQuery ---
# For the workshop we use the sample ecommerce dataset
BIGQUERY_DATASET_ID=demo_ecommerce
BIGQUERY_LOCATION=us   # Change to "EU" if your BQ dataset is in Europe

# --- Dataplex (Module 3 Option A only — skip if not using Dataplex) ---
DATAPLEX_LOCATION=us
DATAPLEX_GLOSSARY_ID=your-glossary-id

# --- Query Logs (optional — used by examples/bigquery_query_log_db.py) ---
# BigQuery region for JOBS_BY_PROJECT view. Defaults to "region-us" if not set.
# BIGQUERY_REGION=region-us

# --- OpenAI ---
OPENAI_API_KEY=sk-...your-key-here...
```

**Find your GCP Project Number:**
```bash
gcloud projects describe YOUR_PROJECT_ID --format="value(projectNumber)"
```

---

## Step 4: Load the Sample Dataset

Create the ecommerce sample dataset in BigQuery:

```bash
make load-ecommerce-dataset
```

This creates a `demo_ecommerce` dataset in your GCP project with tables:
- `customers` — customer records with region and signup date
- `products` — product catalog with category and price
- `orders` — orders with customer reference and total amount
- `order_items` — line items linking orders to products with quantity

Expected output: `Dataset and tables created successfully` (or similar). Takes ~30 seconds.

**Verify in BigQuery console:** Navigate to BigQuery → your project → `demo_ecommerce` and confirm the tables exist.

---

## Step 5: Build the Semantic Graph

Extract BigQuery metadata and load it into Neo4j with embeddings:

```bash
make create-graph
```

This runs the full ETL pipeline:
1. Reads BigQuery `INFORMATION_SCHEMA` for the `demo_ecommerce` dataset
2. Transforms metadata into Pydantic models (Database, Schema, Table, Column nodes)
3. Loads nodes and relationships into Neo4j
4. Creates vector indexes on each node label
5. Generates `text-embedding-3-small` embeddings (768 dimensions) for all nodes

Expected output:
```
Starting workflow...
Creating drivers and clients...
Extracting, transforming, and loading BigQuery data into Neo4j...
Generating embeddings for nodes...
Processing Database nodes...
Processing Schema nodes...
Processing Table nodes...
Processing Column nodes...
Workflow completed successfully!
```

Takes ~60–90 seconds. OpenAI API calls happen during embedding generation.

---

## Step 6: Verify Neo4j Connection

Open Neo4j Browser at your AuraDB URL or `http://localhost:7474` (Desktop).

Run this query to confirm data loaded:

```cypher
MATCH (n) RETURN labels(n) AS label, count(n) AS count
ORDER BY count DESC
```

Expected results (approximate):
| label | count |
|-------|-------|
| Column | ~15–20 |
| Table | 4 |
| Schema | 1 |
| Database | 1 |

Run this to verify vector indexes exist:
```cypher
SHOW VECTOR INDEXES
```

You should see indexes for `Column`, `Table`, `Schema`, and `Database` node labels.

---

## Step 7: Verify the BigQuery MCP Endpoint

Test that the BigQuery MCP server is reachable (replace `YOUR_PROJECT_ID`):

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
        "query": "SELECT table_name FROM `YOUR_PROJECT_ID.demo_ecommerce.INFORMATION_SCHEMA.TABLES`"
      }
    }
  }' \
  https://bigquery.googleapis.com/mcp
```

Expected: JSON response listing the 4 ecommerce table names.

---

## Step 8: Run the Agent

```bash
make agent
```

At the `>` prompt, type:
```
What are the total sales by product category?
```

Expected flow:
1. Agent calls `get_metadata_schema_by_semantic_similarity` → Neo4j returns relevant tables
2. Agent generates SQL with the LLM
3. Agent calls `execute_sql` → BigQuery returns results
4. Agent formats and prints the answer

If this works, you're ready. Type `exit` to quit.

---

## Troubleshooting

See [`../reference/troubleshooting.md`](../reference/troubleshooting.md) for common errors and fixes.

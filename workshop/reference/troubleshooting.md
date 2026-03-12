# Troubleshooting Guide

Common errors encountered during the workshop and how to fix them.

---

## 1. Neo4j Connection Errors

### `ServiceUnavailable: Unable to retrieve routing information`

**Cause:** Wrong URI format or Neo4j not reachable.

**Fix:**
- AuraDB URIs must use `neo4j+s://` prefix (not `bolt://`)
  ```
  # Correct for AuraDB:
  NEO4J_URI=neo4j+s://xxxxxxxx.databases.neo4j.io

  # Correct for local Desktop:
  NEO4J_URI=bolt://localhost:7687
  ```
- For AuraDB: check that your IP isn't blocked. AuraDB Free allows all IPs by default.
- Ping the hostname: `ping xxxxxxxx.databases.neo4j.io` (should resolve)

### `AuthError: The client is unauthorized due to authentication failure`

**Cause:** Wrong username or password in `.env`.

**Fix:**
- For AuraDB: the password was shown once at instance creation. If lost, go to AuraDB console → instance → "Reset password"
- Default username is always `neo4j` for both AuraDB and Desktop

### `ClientError: The database does not exist`

**Cause:** `NEO4J_DATABASE` set to a database name that doesn't exist.

**Fix:**
- For AuraDB Free: set `NEO4J_DATABASE=neo4j` (only one database is available)
- For Desktop: open Neo4j Browser, run `SHOW DATABASES` to see available databases

---

## 2. BigQuery Auth Errors

### `google.auth.exceptions.DefaultCredentialsError`

**Cause:** Application Default Credentials not configured.

**Fix:**
```bash
gcloud auth application-default login
```
Then re-run the failing command.

### `google.api_core.exceptions.Forbidden: 403 Access Denied`

**Cause:** The authenticated GCP account doesn't have BigQuery access to the dataset.

**Fix:**
- Confirm the account used in `gcloud auth application-default login` has BigQuery Data Viewer + BigQuery Job User roles
- Check with: `gcloud auth application-default print-access-token` (should return a token, not an error)
- Verify project: `gcloud config get-value project`

### `google.api_core.exceptions.NotFound: 404 Dataset not found`

**Cause:** `BIGQUERY_DATASET_ID` in `.env` doesn't exist in the project, or `GCP_PROJECT_ID` is wrong.

**Fix:**
- Run `make load-ecommerce-dataset` if you haven't created the sample dataset yet
- Verify dataset exists: `bq ls --project_id=YOUR_PROJECT_ID`
- Check `.env` values match your project and dataset

---

## 3. BigQuery MCP Server Not Responding

### `httpx.ConnectError` or `403 Forbidden` on BigQuery MCP

**Cause:** BigQuery MCP API not enabled or wrong project ID.

**Fix:**
1. Enable the API:
   ```bash
   gcloud beta services mcp enable bigquery.googleapis.com --project=YOUR_PROJECT_ID
   ```
2. Verify `GCP_PROJECT_ID` in `.env` matches the project where the API is enabled
3. Test with curl:
   ```bash
   curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     https://bigquery.googleapis.com/mcp
   ```
   Expected: a JSON response (not a 403/404)

### `google.auth.exceptions.TransportError`

**Cause:** ADC token expired.

**Fix:**
```bash
gcloud auth application-default login
```

---

## 4. OpenAI API Errors

### `openai.AuthenticationError: Incorrect API key`

**Cause:** `OPENAI_API_KEY` in `.env` is wrong or expired.

**Fix:**
- Verify the key at [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- Make sure there are no trailing spaces in the `.env` value
- The key must start with `sk-`

### `openai.RateLimitError: 429 Too Many Requests`

**Cause:** Hitting OpenAI rate limits (common with large embedding batches).

**Fix:**
- The embedding workflow processes in batches of 100 nodes with automatic retry
- If persistent: wait 60 seconds and re-run `make create-graph`
- For the workshop dataset (~20 columns), this should not occur

### `openai.BadRequestError: 400 invalid dimensions`

**Cause:** Trying to use a different embedding model than what created the vector index.

**Fix:**
- The workshop uses `text-embedding-3-small` with 768 dimensions
- If you change the model or dimensions, you must delete the vector indexes and regenerate:
  ```cypher
  // Drop and recreate indexes:
  DROP INDEX column_vector_index IF EXISTS
  DROP INDEX table_vector_index IF EXISTS
  // Then re-run: make create-graph
  ```

---

## 5. Embeddings Not Found / Vector Search Returns Nothing

### Vector search returns 0 results

**Cause 1:** Vector index doesn't exist yet.

**Fix:**
```cypher
SHOW VECTOR INDEXES
```
If empty, re-run `make create-graph` (embeddings step may have been skipped).

**Cause 2:** Embeddings not generated (all nodes have `embedding: null`).

**Fix:**
```cypher
MATCH (c:Column) WHERE c.embedding IS NULL RETURN count(c)
```
If this returns > 0, embeddings weren't generated. Re-run `make create-graph` (not `make create-graph-no-embeddings`).

**Cause 3:** Similarity threshold too high (default is 0.5).

**Symptom:** The agent uses `get_full_metadata_schema` instead of the semantic tool.
**Note:** This is expected behavior — the agent falls back gracefully. If this happens consistently, check that column descriptions exist in your dataset (descriptions must be populated for embeddings to be meaningful).

---

## 6. Agent Produces Wrong SQL

### Agent writes SQL for the wrong tables

**Cause:** Semantic search isn't finding the right columns because descriptions are generic or missing.

**Fix:**
- Add descriptions to tables/columns via Neo4j Browser:
  ```cypher
  MATCH (t:Table {name: 'orders'})
  SET t.description = 'Contains all customer orders with status and total amount'
  ```
  Then re-run embeddings for the Table label.

- Check what semantic search is returning for the question:
  ```cypher
  // Test with a proxy embedding (see cypher-queries.md)
  ```

### Agent references non-existent tables or columns

**Cause:** LLM is hallucinating — not using the schema context provided by the MCP server.

**Fix:**
- This indicates the `get_metadata_schema_by_semantic_similarity` tool returned no results (empty context)
- Check: did `make create-graph` complete fully including embeddings?
- Try: run `make agent` and type `get full schema` — if the agent can list all tables, the graph is loaded but semantic search is failing

### Agent produces syntactically incorrect SQL

**Cause:** LLM model limitation (less common with gpt-4o-mini on standard queries).

**Fix:**
- Inspect the SQL in the tool trace output
- Try asking the question with more explicit column references: "sum of total_amount from orders by product category"
- This is a prompt engineering issue — adding more context to the system prompt can help (beyond workshop scope)

---

## 7. Dataplex Connector Limitations

### `google.api_core.exceptions.NotFound: 404 Glossary not found`

**Cause:** `DATAPLEX_GLOSSARY_ID` in `.env` doesn't exist.

**Fix:** Use Option B (manual glossary) in Module 3 instead.

### BusinessTerms loaded but not linked to columns

**Cause:** Dataplex `entityLink` associations between glossary terms and BigQuery columns were not configured in Dataplex.

**Explanation:** The Dataplex connector reads entityLink associations to create `REFERS_TO` relationships. If these aren't set up in Dataplex, terms will load as disconnected nodes.

**Fix:** After running the Dataplex workflow, add manual links via Cypher:
```cypher
MATCH (bt:BusinessTerm {name: 'Total Revenue'})
MATCH (c:Column {name: 'total_amount'})<-[:HAS_COLUMN]-(t:Table {name: 'orders'})
MERGE (bt)-[:REFERS_TO]->(c)
```

### No PK/FK information from Dataplex

**Cause:** Dataplex's metadata catalog does not currently expose primary key and foreign key constraint information.

**Explanation:** Unlike the BigQuery INFORMATION_SCHEMA connector, Dataplex reads from the Universal Catalog which doesn't include constraint metadata. FK relationships will be absent from the graph.

**Workaround:** After running the Dataplex workflow, add FK relationships manually:
```cypher
MATCH (fk:Column {name: 'customer_id'})<-[:HAS_COLUMN]-(orders:Table {name: 'orders'})
MATCH (pk:Column {name: 'id'})<-[:HAS_COLUMN]-(customers:Table {name: 'customers'})
MERGE (fk)-[:REFERENCES]->(pk)
```
Or use the BigQuery connector for schema extraction and the Dataplex connector only for glossary.

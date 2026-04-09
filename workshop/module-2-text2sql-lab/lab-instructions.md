# Module 2: Text2SQL Lab

**Duration:** 60–75 minutes
**Audience:** All participants; technical participants follow along in `text2sql_lab.ipynb`
**Goal:** Build a working Text2SQL agent from scratch using the sample ecommerce dataset

---

## Overview: What We're Building and Why It Works

We're going to extract schema metadata from BigQuery, load it into a Neo4j knowledge graph with vector embeddings, and then run an agent that converts natural language questions into SQL queries.

The key insight: instead of dumping the entire DDL into the LLM's context window, we use semantic similarity search to find the _relevant_ tables for a given question, then pass only that structured context to the LLM. The Neo4j graph stores not just table and column names — it also captures foreign key relationships, data types, example values, and (in Module 3) business terminology.

**The pipeline:**
```
BigQuery INFORMATION_SCHEMA
    → ETL (extract, transform, load)
    → Neo4j Graph (Database → Schema → Table → Column)
    → OpenAI Embeddings (text-embedding-3-small, 768 dims)
    → MCP Server (semantic similarity search)
    → Text2SQL Agent (LangChain + LangGraph)
    → BigQuery (SQL execution)
```

---

## Step 1: Explore the Sample Dataset in BigQuery

Open the BigQuery console and navigate to your `demo_ecommerce` dataset.

You should see 4 tables:

| Table | Description |
|-------|-------------|
| `customers` | Customer records — id, name, email, region, signup_date |
| `products` | Product catalog — id, name, category, price, stock_quantity |
| `orders` | Order headers — id, customer_id (FK), order_date, status, total_amount |
| `order_items` | Line items — id, order_id (FK), product_id (FK), quantity, unit_price |

**Key schema observations:**
- `orders.customer_id` references `customers.id` (FK join)
- `order_items.order_id` references `orders.id` (FK join)
- `order_items.product_id` references `products.id` (FK join)

Any meaningful aggregation query (e.g., "sales by category") requires a join chain: `order_items` → `products` for category, `order_items` → `orders` for amounts. The semantic graph will make this join path explicit for the LLM.

---

## Step 2: Run the ETL Pipeline

From inside `text2sql-template/`, run:

```bash
make create-graph
```

**What this does, step by step:**

1. **Extract** — Reads `INFORMATION_SCHEMA.TABLES`, `INFORMATION_SCHEMA.COLUMNS`, and `INFORMATION_SCHEMA.TABLE_CONSTRAINTS` from BigQuery for your `demo_ecommerce` dataset
2. **Transform** — Validates and transforms each row into Pydantic models: `Database`, `Schema`, `Table`, `Column`, `References` (FK relationships)
3. **Load** — Uses `MERGE` Cypher queries to load nodes and relationships into Neo4j (idempotent — safe to re-run)
4. **Embed** — Creates a vector index for each node label, then calls OpenAI `text-embedding-3-small` to generate 768-dimension embeddings for each node's `description` field, and writes them back to Neo4j

**Expected output:**
```
Starting connector...
Extracting, transforming, and loading BigQuery data into Neo4j...
Generating embeddings for nodes...
Processing Database nodes...
Processing Schema nodes...
Processing Table nodes...
Processing Column nodes...
Connector completed successfully!
```

_If you see errors, check `../reference/troubleshooting.md`._

---

## Step 3: Explore the Semantic Graph in Neo4j Browser

Open Neo4j Browser. Run each query to explore what was loaded:

**Count all nodes:**
```cypher
MATCH (n) RETURN labels(n) AS label, count(n) AS count ORDER BY count DESC
```

**See the full graph (limit for readability):**
```cypher
MATCH (n)-[r]->(m) RETURN n, r, m LIMIT 100
```

**Browse table nodes:**
```cypher
MATCH (t:Table) RETURN t.name AS table, t.description AS description
```

**See columns for the orders table:**
```cypher
MATCH (t:Table {name: 'orders'})-[:HAS_COLUMN]->(c:Column)
RETURN c.name, c.type, c.is_primary_key, c.is_foreign_key
ORDER BY c.is_primary_key DESC, c.name
```

**See foreign key relationships:**
```cypher
MATCH (c1:Column)-[:REFERENCES]->(c2:Column)
RETURN c1.name AS from_column, c2.name AS to_column
```

**Verify vector indexes:**
```cypher
SHOW VECTOR INDEXES
```

> **Discussion:** Ask the room — "Notice that the graph explicitly shows the join path from `order_items` to `orders` to `customers` to `products`. When the LLM asks for schema context about 'sales by category', the MCP server traverses these relationships and returns the complete join path. This is what makes the SQL generation reliable."

---

## Step 4: Test the MCP Server's Semantic Search

Before running the full agent, let's test the semantic search directly.

In your Neo4j Browser, run a vector similarity query to see what the MCP server would return for the question "sales by category":

```cypher
CALL db.index.vector.queryNodes('column_vector_index', 10,
  // Note: in practice the MCP server embeds the query via OpenAI first
  // Use this to explore an existing node's embedding as a proxy:
  (MATCH (c:Column {name: 'total_amount'}) RETURN c.embedding LIMIT 1)[0]
)
YIELD node AS col, score
MATCH (col)<-[:HAS_COLUMN]-(t:Table)
RETURN t.name AS table, col.name AS column, round(score * 100) / 100 AS similarity
ORDER BY similarity DESC
```

You'll see which columns and tables are most semantically similar — these are what the agent will receive as context.

---

## Step 5: Run the Text2SQL Agent

```bash
make agent
```

Try these pre-defined questions (paste them at the `>` prompt):

**Question 1: Aggregation with join**
```
What are the total sales by product category?
```
Expected behavior: Agent finds `order_items`, `products`, `orders` via semantic search → generates a JOIN query summing `total_amount` grouped by `products.category`

**Question 2: Top-N with filtering**
```
Which customers have spent the most in the last 30 days?
```
Expected behavior: Agent joins `orders` to `customers`, filters by `order_date`, aggregates `total_amount`, orders descending

**Question 3: Simple aggregation**
```
What's the average order value per customer?
```
Expected behavior: Agent uses `orders` table, groups by `customer_id`, averages `total_amount`

---

## Step 6: Examine the Agent's Reasoning

Watch the tool trace output when the agent runs:

```
Calling tools: ['get_metadata_schema_by_semantic_similarity']
```
→ Agent is querying Neo4j for relevant schema

```
Calling tools: ['execute_sql']
```
→ Agent has generated SQL and is sending it to BigQuery

Notice the agent calls `get_metadata_schema_by_semantic_similarity` _before_ generating any SQL. The returned `TableContext` includes: table name, column names and types, FK references, and example values — everything the LLM needs for accurate SQL.

If the agent calls `get_full_metadata_schema` instead, it's falling back to the full schema because similarity search didn't return confident results (score threshold is 0.5). This can happen with very general questions.

---

## Discussion Questions

1. "What natural language questions do your analysts ask your data warehouse every day? Try one."
2. "How many tables does your production warehouse have? What would happen to context window usage without semantic search?"
3. "The agent correctly joined 3 tables to answer 'sales by category'. What was the join path? How did the graph capture it?"
4. "What would break if we removed the FK relationships from the graph and only had column embeddings?"

---

## What's Next

In Module 3, we'll add business terminology to the graph — so the agent understands "total revenue" means `orders.total_amount`, and "active customers" means customers with recent orders. Before/after comparison shows how enrichment improves SQL accuracy on business-language questions.

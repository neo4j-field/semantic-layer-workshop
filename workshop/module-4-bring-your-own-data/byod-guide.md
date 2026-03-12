# Module 4: Bring Your Own Data

**Duration:** 20–30 minutes (stretch goal)
**Audience:** SE + technical participants
**When to use:** Only if Module 2 is complete and the customer has a BigQuery dataset available

---

## When to Use This Module

Run this module when:
- Module 2 completed successfully with the sample dataset
- The customer has a BigQuery dataset accessible with your current ADC credentials
- At least one technical participant wants to see it with real data
- Time allows (skip this entirely if you're running late — protect Module 5)

This is often the highest-value moment of the workshop. The message is simple: **same code, different dataset**. The semantic graph adapts to any BigQuery schema with zero code changes.

---

## Prerequisites

Before starting:

1. **Customer dataset access** — confirm the participant's GCP ADC has read access to their dataset:
   ```bash
   bq ls --project_id=THEIR_PROJECT_ID THEIR_DATASET_ID
   ```
   If this returns table names, you have access.

2. **Dataset size** — the ETL works best with datasets up to a few hundred tables. Very large datasets (1000+ tables) will work but embeddings take longer. For a demo, ask the customer to point to a smaller dataset or subset.

3. **Primary and foreign key constraints** — ideally the customer's BigQuery dataset has PK/FK constraints defined in INFORMATION_SCHEMA. If not, the graph will still load (you'll get table and column nodes), but FK relationships and join paths won't be captured. This is worth flagging honestly: "Without FK constraints, the graph is still useful for semantic search, but the LLM won't know the join path automatically."

---

## Steps

### Step 1: Update the `.env` File

Open `text2sql-template/.env` and change:

```bash
# Point to the customer's dataset:
GCP_PROJECT_ID=customer-gcp-project-id
BIGQUERY_DATASET_ID=customer_dataset_name
```

Leave all Neo4j and OpenAI variables unchanged.

---

### Step 2: Clear the Current Neo4j Graph

This step removes the sample dataset graph so we start fresh:

```bash
# In Neo4j Browser:
MATCH (n) DETACH DELETE n
```

Confirm it's empty:
```bash
MATCH (n) RETURN count(n) AS total_nodes
```
Expected: `total_nodes: 0`

---

### Step 3: Re-Run the ETL Pipeline

```bash
cd text2sql-template/
make create-graph
```

This runs the same ETL as Module 2, now against the customer's dataset. Watch the output — note how many tables and columns are extracted.

**Talking point:** "Same code, same commands. The only thing that changed was the dataset ID in the config file. The ETL pattern is designed to be repointed at any BigQuery dataset."

---

### Step 4: Ask Questions About the Customer's Data

Once the graph is built, run the agent:

```bash
make agent
```

Ask the customer: **"What questions do your analysts ask your data warehouse most frequently?"**

Use their answers as the test questions. If they've never tried asking in natural language, suggest variations of:
- "What are the top 10 [their entity] by [their metric]?"
- "How has [their metric] trended over the last [time period]?"
- "Which [their entity] has the highest/lowest [their metric]?"

---

## Capturing the Technical Win

**This is the technical win artifact.** When the agent correctly answers a question about the customer's own data:

1. Take a screenshot of the terminal showing:
   - The natural language question
   - The SQL the agent generated
   - The results from BigQuery

2. Note which tables were retrieved via semantic search (the tool trace shows: `Calling tools: ['get_metadata_schema_by_semantic_similarity']`)

3. Ask the customer's technical lead: "Does that SQL look correct to you?" — their verbal confirmation is the win.

---

## Talking Points

**If the agent produces wrong SQL:**
> "This is useful feedback — it tells us the column descriptions in your schema need enrichment, or that there are ambiguous column names. In a POC, we'd spend time enriching the descriptions and adding business terms to improve accuracy. This is expected with a cold-start graph."

**If the agent produces correct SQL on the first try:**
> "This is what happens when your schema is well-described. In production, adding a query log connector would continuously improve the graph based on actual query patterns — essentially learning from your analysts."

**If the dataset has no PK/FK constraints:**
> "Without FK constraints, the LLM doesn't know the join path automatically. We'd address this in the POC either by adding constraints to your schema, or by adding join relationship hints directly to the graph — that's a one-time enrichment step."

**"This is the same code you'd run in production":**
> "Yes — the only production differences are: running the ETL on a schedule to stay fresh with schema changes, using AuraDB instead of local Neo4j, and optionally connecting the query log pipeline to learn from real usage over time."

---

## Resetting to the Sample Dataset

After the demo, reset to the sample dataset for any follow-up demonstrations:

1. Update `.env` back to:
   ```bash
   GCP_PROJECT_ID=your-project-id
   BIGQUERY_DATASET_ID=demo_ecommerce
   ```

2. Clear Neo4j:
   ```cypher
   MATCH (n) DETACH DELETE n
   ```

3. Re-run:
   ```bash
   make create-graph
   ```

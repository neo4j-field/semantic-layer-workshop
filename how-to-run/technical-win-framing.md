# Module 5: Technical Win Framing

**Duration:** 20–30 minutes
**Audience:** SE (closing the workshop with the full room)
**Goal:** Crystallize what was proven, agree on next steps, capture the win

---

## What We Proved Today

Work through this checklist live with the room. Check each item as the customer confirms:

- [ ] **Schema extracted:** BigQuery INFORMATION_SCHEMA loaded into Neo4j with no data movement (metadata only)
- [ ] **Graph built:** Database → Schema → Table → Column with explicit FK relationship paths
- [ ] **Semantic search working:** Vector similarity search on 768-dim embeddings returns relevant tables for natural language questions
- [ ] **Natural language → SQL validated:** Agent correctly answered at least 3 questions, including at least one multi-table join
- [ ] **Business terms linked:** `BusinessTerm` nodes connected to `Column` nodes via glossary (Module 3)
- [ ] **Enrichment improves accuracy:** Business-language questions return better results after glossary loading
- [ ] *(If Module 4 ran)* **Customer data validated:** Agent correctly queried customer's own BigQuery dataset

Ask the room: "Which of these items was the most surprising or valuable to you?"

---

## Technical Win Criteria Template

Fill in customer-specific values. This becomes your SFDC close criteria.

```
Customer: ___________________________
SE: _________________________________
Date: ______________________________

Technical Win Criteria — Neo4j Semantic Layer

✅ DEMONSTRATED:
  - ETL pipeline extracted [N] tables, [N] columns from [DATASET_ID]
  - Semantic graph built in Neo4j with vector indexes on all node labels
  - Agent answered "[QUESTION]" correctly using [TABLE_1] JOIN [TABLE_2]
  - Business terms loaded for [N] terms across [N] categories
  - [If Module 4] Agent answered "[CUSTOMER_QUESTION]" correctly on customer data

NEXT STEP AGREED:
  [ ] POC scoping call scheduled for: ___________
  [ ] Stakeholder confirmed: ___________________
  [ ] Technical lead confirmed: ________________
```

---

## Next Steps Framework

Present these three tracks. Ask the customer which is most appropriate for their situation.

### Track 1: POC (2–4 weeks)

**Goal:** Validate accuracy on a production-representative dataset

**Steps:**
1. Customer provides access to a production or production-like BigQuery dataset
2. Run ETL against customer dataset; measure semantic search precision (are the right tables returned?)
3. Build a question set from real analyst queries (10–20 questions)
4. Measure: what percentage does the agent answer correctly with unmodified SQL?
5. Identify enrichment opportunities: add descriptions, business terms, and FK constraints where missing
6. Re-measure after enrichment
7. Present accuracy improvement as the POC result

**Success criteria:** >80% correct SQL on the question set, with a clear improvement path for the remainder.

---

### Track 2: Pilot (4–8 weeks)

**Goal:** Integrate with the customer's existing BI/AI tooling

**Typical integrations:**
- **Notebook / Jupyter environment:** embed the agent as a Python library; analysts type questions in cells
- **Slack bot:** wrap the agent in a Slack app; analysts ask questions in a channel
- **BI tool embed:** surface the agent in Looker, Tableau, or Power BI via an API wrapper
- **Internal chatbot:** integrate with the customer's existing LLM chat interface via MCP

**Key conversation:** "What tool do your analysts live in today? That's where we want to surface this capability."

---

### Track 3: Production (8–12 weeks)

**Goal:** Managed, scalable deployment

**Architecture upgrades for production:**

| Component | Workshop | Production |
|-----------|---------|-----------|
| Neo4j | AuraDB Free / Desktop | AuraDB Enterprise or self-hosted Neo4j 5 cluster |
| ETL trigger | Manual (`make create-graph`) | Scheduled job (Cloud Scheduler, Airflow, dbt hook) |
| Query log connector | Not used | Available — see `examples/bigquery_query_log_db.py` |
| Multi-tenant | Single dataset | Multiple datasets, namespaced in the graph |
| Monitoring | None | LLM observability (LangSmith or equivalent) |
| Business terms | Manual Cypher | Synced from Dataplex, Collibra, or Alation |

---

## Architecture Patterns for Production

### Multi-Tenant Pattern

For customers with multiple datasets or business units:

```cypher
// Each dataset gets its own Database node
// Namespaced by project_id + dataset_id
MATCH (db:Database {id: 'project-a.dataset-sales'})
MATCH (db:Database {id: 'project-b.dataset-hr'})
// Single graph, multiple namespaces
// Semantic search scoped by Database node filter
```

### Continuous Enrichment via Query Logs

Two query log connectors are now available in `text2sql-template/examples/`:

**Option 1 — From BigQuery JOBS_BY_PROJECT** (`examples/bigquery_query_log_db.py`):
Reads actual query history directly from BigQuery's audit log. Requires BigQuery admin access.
```bash
# Last 30 days, up to 100 queries (defaults)
uv run examples/bigquery_query_log_db.py

# Custom range and limit
uv run examples/bigquery_query_log_db.py --start-date "2024-01-01" --end-date "2024-01-31" --limit 500
```
Env var: `BIGQUERY_REGION` (default: `region-us`) — set if your BQ region differs.

**Option 2 — From a local JSON file** (`examples/bigquery_query_log_file.py`):
Loads query logs from an exported JSON file via `QueryLogWorkflow`. Useful when direct BQ access isn't available.
```bash
uv run examples/bigquery_query_log_file.py
# reads from datasets/bigquery_query_logs.json by default
```

**What the connector creates in Neo4j:**
```
Production BQ Query Logs
    → Query nodes linked via USES_TABLE and USES_COLUMN relationships
    → Reveals which tables and columns are actually used together in practice
    → Improves semantic search ranking for frequently co-queried columns
```

### AuraDB Sizing Guide (rough)

| Schema Size | Tables | Columns | Recommended AuraDB Tier |
|-------------|--------|---------|------------------------|
| Small | < 50 | < 500 | Free |
| Medium | 50–500 | 500–5000 | Professional |
| Large | 500+ | 5000+ | Enterprise |

---

## How to Capture the Win in SFDC

Update the opportunity with:

- **Stage:** Move to "Technical Validation" or equivalent
- **Close criteria met:** Check "Technical Proof of Concept Demonstrated"
- **Next step:** Date of POC scoping call
- **Notes:** Paste the Technical Win Criteria block from above (with customer-specific values)
- **Products:** Neo4j AuraDB (appropriate tier), Professional Services (if ETL customization needed)
- **Attachments:** Screenshot of agent answering customer-specific question (if Module 4 ran)

**Tag your SE manager** so they can provide support for the POC proposal.

---

## Follow-Up Email Template

Send within 24 hours of the workshop:

---

**Subject:** Next Steps — Neo4j Semantic Layer Workshop

Hi [NAME],

Thanks for the time today. Quick summary of what we validated:

- Extracted schema from [DATASET_ID] into a Neo4j semantic graph in under 2 minutes
- Text2SQL agent correctly answered [N] natural language questions, including [EXAMPLE_QUESTION]
- Business term enrichment improved accuracy on business-language queries

**What I said I'd send:**
- [Link to this workshop repo / materials]
- [Any specific docs you mentioned during the session]

**Proposed next step:** A 30-minute POC scoping call with [TECHNICAL_LEAD] to define the question set and dataset scope for a formal accuracy evaluation.

Are you available [DATE_1] or [DATE_2]?

[YOUR NAME]

---

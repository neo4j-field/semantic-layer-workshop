# Neo4j Semantic Layer Workshop — SE Guide

**Internal use only.** This workshop validates the Neo4j semantic layer use case (Text2SQL + Data Catalogue Enrichment) and positions for a technical win with a mixed technical/business audience in ~3.5 hours.

---

## What This Workshop Achieves

By the end of the session, the customer will have:

1. **Seen it work** — a live agent answering natural language questions about their (or sample) data using Neo4j as the semantic memory layer.
2. **Understood why it works** — graph structure captures relationships and business context that vector RAG alone cannot.
3. **Run the code themselves** — technical participants will have executed the ETL pipeline and queried the graph.
4. **A clear path forward** — POC criteria, integration patterns, and next steps documented.

**Technical win criteria:**
- Agent correctly generates SQL for at least 3 natural language questions
- Customer technical lead acknowledges semantic search is surfacing the right tables
- Stakeholder agrees to a POC scoping call

---

## Workshop Agenda

| Module | Duration | Format | Audience |
|--------|----------|--------|----------|
| **Module 1: Introduction** | 30–40 min | Presentation + live teaser | All |
| **Module 2: Text2SQL Lab** | 60–75 min | Hands-on + walkthrough | All (technical follow notebook) |
| **Module 3: Data Catalogue Enrichment** | 30–45 min | Hands-on + discussion | All (technical follow notebook) |
| **Module 4: Bring Your Own Data** | 20–30 min | Live demo | All |
| **Module 5: Technical Win Framing** | 20–30 min | Facilitated discussion | All |
| **Total** | **~3.5 hours** | | |

Build in a 10-minute break after Module 2.

---

## Pre-Workshop Checklist

Complete these **at least 3 days before** the workshop:

- [ ] Read [`setup/prerequisites.md`](setup/prerequisites.md) — confirm GCP, Neo4j, and OpenAI access
- [ ] Follow [`setup/environment-setup.md`](setup/environment-setup.md) end-to-end and verify the agent runs
- [ ] Run `make agent` and confirm "total sales by category" returns correct results
- [ ] Optionally: ask customer for a BigQuery dataset to use in Module 4
- [ ] Send participants the environment setup guide if they'll run notebooks locally

---

## How to Adapt for Different Customers

| Scenario | Adaptation |
|----------|-----------|
| **Short on time (2 hrs)** | Skip Module 3 deep-dive; show enrichment as a 5-min demo only |
| **Pure technical audience** | Spend more time in notebooks; skip business framing slides |
| **Pure business audience** | Run Module 2 as a demo only; focus on Module 1 and Module 5 |
| **Customer has Dataplex** | Use Option A in Module 3 notebook instead of manual glossary |
| **Customer has their own BQ data** | Go straight to Module 4 after Module 2 |
| **Snowflake / Redshift customer** | Acknowledge connector roadmap; focus on graph layer value |

---

## File Map

```
workshop/
├── README.md                              # This file — SE entry point
├── facilitator-guide.md                   # Timing, talking points, Q&A prep
├── setup/
│   ├── prerequisites.md                   # Accounts, tools, access needed (1 week before)
│   └── environment-setup.md               # Step-by-step install + .env guide
├── module-1-introduction/
│   └── slide-outline.md                   # Slide-by-slide talking points (30–40 min)
├── module-2-text2sql-lab/
│   ├── lab-instructions.md                # Participant narrative guide (60–75 min)
│   └── text2sql_lab.ipynb                 # Runnable notebook — ETL + agent demo
├── module-3-data-catalogue-enrichment/
│   ├── lab-instructions.md                # Participant narrative guide (30–45 min)
│   └── data_catalogue_lab.ipynb           # Runnable notebook — glossary + enriched queries
├── module-4-bring-your-own-data/
│   └── byod-guide.md                      # Stretch goal: swap in customer's BQ dataset
├── module-5-technical-win/
│   └── technical-win-framing.md           # SE closing playbook + next steps framework
└── reference/
    ├── cypher-queries.md                  # Copy-paste Cypher library for Neo4j Browser
    └── troubleshooting.md                 # Common errors and fixes
```

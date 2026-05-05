# Neo4j Semantic Layer Workshop

A hands-on workshop for building a **semantic layer** on top of a relational data warehouse using Neo4j — enabling accurate natural language to SQL with an AI agent.

## What You'll Build

A graph-based semantic layer that sits between an AI agent and BigQuery. The agent uses Neo4j to find the right tables and columns for any natural language question, then generates and executes the SQL.

By the end of the workshop, you'll be able to ask questions like _"Which customers have an active subscription and an open critical support ticket?"_ and get back a correct SQL query and formatted results — without writing a single line of SQL yourself.

![simple-graph-example](images/tables-columns-both.png)

```
Natural language question
        ↓
  Neo4j (semantic search)
  → returns relevant tables, columns, FK paths
        ↓
  LLM (SQL generation)
        ↓
  BigQuery (execution)
        ↓
  Answer
```

## Modules

| Module | Description |
|--------|-------------|
| [Setup](module-0/prerequisites.md) | Accounts, API keys, and environment configuration |
| [Module 1: Introduction](module-1/README.md) | Why semantic layers, why graph, how the architecture works |
| [Module 2: Build the Semantic Layer](module-2/README.md) | ETL pipeline: BigQuery → Neo4j graph + vector embeddings |
| [Module 3: Run an Agent](module-3/README.md) | Connect Claude Desktop via MCP and explore the ACME dataset |
| [Module 4: Bring Your Own Data](module-4/README.md) | Load any schema into Neo4j using CSV files |

## Getting Started

**1. Complete the prerequisites** (accounts and API keys):

→ [`module-0/prerequisites.md`](module-0/prerequisites.md)

**2. Set up your environment:**

```bash
git clone https://github.com/neo4j-field/semantic-layer-workshop.git
cd semantic-layer-workshop
uv sync
cp .env.example .env
# Edit .env with your credentials
```

→ [`module-0/environment-setup.md`](module-0/environment-setup.md)

**3. Start with Module 1** — [`module-1/README.md`](module-1/README.md)

## Requirements

- Python 3.12+, [uv](https://docs.astral.sh/uv/)
- Google Cloud project with BigQuery enabled
- Neo4j instance ([AuraDB Free](https://neo4j.com/cloud/aura/) or Desktop)
- OpenAI API key

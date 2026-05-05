# Neo4j Semantic Layer Workshop

A hands-on workshop for building a **semantic layer** on top of a relational data warehouse using Neo4j — enabling accurate natural language to SQL with an AI agent.

## What You'll Build

A graph-based semantic layer that sits between an AI agent and BigQuery. The agent uses Neo4j to find the right tables and columns for any natural language question, then generates and executes the SQL.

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
| [Module 1: Introduction](workshop/module-1/README.md) | Why semantic layers, why graph, how the architecture works |
| [Module 2: Build the Semantic Layer](workshop/module-2/README.md) | ETL pipeline: BigQuery → Neo4j graph + vector embeddings |
| [Module 3: Run an Agent](workshop/module-3/README.md) | Connect Claude Desktop via MCP and explore the ACME dataset |
| [Module 4: Bring Your Own Data](workshop/module-4/README.md) | Load any schema into Neo4j using CSV files |

## Getting Started

**1. Complete the prerequisites** (accounts and API keys):

→ [`workshop/setup/prerequisites.md`](workshop/setup/prerequisites.md)

**2. Set up your environment:**

```bash
git clone https://github.com/neo4j-field/semantic-layer-workshop.git
cd semantic-layer-workshop
uv sync
cp .env.example .env
# Edit .env with your credentials
```

→ [`workshop/setup/environment-setup.md`](workshop/setup/environment-setup.md)

**3. Start with Module 1** — [`workshop/module-1/README.md`](workshop/module-1/README.md)

## Requirements

- Python 3.12+, [uv](https://docs.astral.sh/uv/)
- Google Cloud project with BigQuery enabled
- Neo4j instance ([AuraDB Free](https://neo4j.com/cloud/aura/) or Desktop)
- OpenAI API key

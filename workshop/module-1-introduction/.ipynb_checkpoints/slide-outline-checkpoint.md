# Module 1: Introduction — Slide Outline

**Duration:** 30–40 minutes
**Audience:** All participants (SE presents, mixed technical + business room)
**Goal:** Frame the problem, position Neo4j as the solution, and tease the demo

---

## Slide 1: Title

**"Natural Language to SQL: Neo4j as the Semantic Layer"**

_Suggested talking points:_
- "Today we're going to show you how to connect any LLM to your data warehouse in a way that actually works — and then you're going to run it yourself."
- "By the end of this session, you'll have a working agent that can answer natural language questions about your data. More importantly, you'll understand why the approach works and how it fits your architecture."

---

## Slide 2: The Problem — "Why is Text2SQL Hard?"

**Headline:** LLMs don't know your schema

**Talking points:**

_For business stakeholders:_
- "Every BI team has tried asking ChatGPT or Copilot to query their data. The results are unreliable because LLMs don't know what's in your warehouse — they guess table names, join conditions, column types."
- "The failure mode isn't obvious. The LLM confidently generates SQL that runs — but returns wrong results because it picked the wrong table."

_For technical participants:_
- "The standard Text2SQL approach: dump the full DDL into the prompt context, ask the LLM to generate SQL. Problems: (1) large schemas exceed context windows, (2) no semantic understanding of business terminology, (3) foreign key relationships are implicit in DDL text, not explicit for the LLM."
- "Even with retrieval-augmented approaches using vector search on column embeddings, you lose the relational structure — the LLM doesn't know that `order_items.order_id` references `orders.id`."

**Key message:** The LLM needs a _map_ of your data, not just a list of tables.

---

## Slide 3: The Solution — Neo4j as a Semantic Layer

**Headline:** Graph = Context. Neo4j is the semantic memory that makes any LLM data-aware.

**Talking points:**

_The graph model:_
- "Neo4j stores your schema as a connected graph: Database → Schema → Table → Column, with explicit REFERENCES relationships for foreign keys."
- "Each node has a description field and a vector embedding. The MCP server does semantic similarity search: given a natural language question, it finds the most relevant columns and traverses the graph to return complete table context — columns, types, FK joins, example values."
- "This is not retrieval-augmented generation on a document corpus. This is a structured knowledge graph with semantic search on top."

_Competitive framing:_
- "Vector-only RAG (Pinecone, pgvector) finds similar columns but loses the relational structure. The LLM gets isolated column hits without knowing the join path."
- "A static catalog (Collibra, Alation) stores business metadata but isn't queryable at LLM inference time in a structured way."
- "Neo4j bridges both: structured graph for relationships + vector embeddings for semantic search, exposed via a standard MCP interface that any LLM agent can call."

---

## Slide 4: Architecture Diagram

**Show the full pipeline diagram:**

```
User Question
    ↓
Text2SQL Agent (LangChain + LangGraph)
    ↓
    ├── Local MCP Server → Neo4j: vector similarity → relevant table schemas
    ├── LLM (gpt-4o-mini) → generates SQL from schema context
    └── BigQuery MCP Server → executes SQL → returns results
```

_Talking points:_
- "The agent has two MCP tools: one that queries Neo4j for schema context, and one that executes SQL in BigQuery."
- "The Neo4j MCP tool does the smart work: it embeds the user's question, finds the top 10 most similar column embeddings, traverses the graph to get their parent tables, and returns a structured `TableContext` object with everything the LLM needs to write correct SQL."
- "MCP is the Model Context Protocol — an open standard for connecting LLMs to data sources. BigQuery has an official remote MCP server; our Neo4j server is a local FastMCP server."

_For technical participants — highlight the ETL:_
- "The graph is built once (or on a schedule) by reading BigQuery INFORMATION_SCHEMA, transforming it into Pydantic models, and loading it into Neo4j. The ETL is about 50 lines of Python."

---

## Slide 5: The Two Use Cases

**Use Case 1: Text2SQL**

- Natural language question → SQL query → results
- Powered by: Neo4j semantic search identifies relevant tables; LLM writes SQL; BigQuery executes
- Value for business: analysts without SQL skills can query the warehouse
- Value for engineering: reduces ad-hoc SQL requests; self-service analytics

**Use Case 2: Data Catalogue Enrichment**

- Business terminology linked to technical column names in the graph
- "Total revenue" → `orders.total_amount`; "active customers" → `customers` WHERE `status = 'active'`
- Powered by: Glossary → Category → BusinessTerm graph nodes connected to Column nodes
- Value for business: the agent speaks your language, not your schema's language
- Value for governance: business terms are first-class graph nodes, not just spreadsheet comments

**Key message:** These use cases compound — enrichment makes Text2SQL more accurate; Text2SQL gives immediate ROI that funds enrichment investment.

---

## Slide 6: The Stack

| Component | Technology | Role |
|-----------|-----------|------|
| Data Warehouse | BigQuery | Source of truth for data |
| Semantic Graph | Neo4j | Stores schema + embeddings + business terms |
| Embeddings | OpenAI `text-embedding-3-small` | Vector search on schema |
| Agent | LangChain + LangGraph | Orchestrates MCP tools + LLM |
| LLM | OpenAI `gpt-4o-mini` | Generates SQL from schema context |
| MCP | FastMCP (local) + BigQuery MCP (remote) | Connects agent to Neo4j and BigQuery |

_Talking points:_
- "All open-source or standard APIs except Neo4j and OpenAI. The MCP interface is LLM-agnostic."
- "The Neo4j graph is the only persistent component that requires setup. Everything else is stateless."

---

## Slide 7: Live Teaser (30-second demo)

**Switch to terminal. Run:**
```bash
cd text2sql-template/
make agent
```

**At the prompt, type:**
```
What are the total sales by product category?
```

**Narrate as it runs:**
- "First it's calling Neo4j — finding the most semantically similar columns to 'sales by category'."
- "Now it's calling the LLM — here's the SQL it generated." (pause for effect)
- "Now executing in BigQuery — and here are the results."

**Don't explain further. Let the room react. Then:**
- "In the next 75 minutes, you're going to build exactly this from scratch. Let's go."

---

## Slide 8: Session Agenda

| Module | Time | What You'll Do |
|--------|------|----------------|
| **Module 2: Text2SQL Lab** | 60–75 min | Run the ETL, build the graph, ask questions |
| **Module 3: Data Catalogue Enrichment** | 30–45 min | Add business terms, re-run with richer context |
| **Module 4: Your Data** *(optional)* | 20–30 min | Point the agent at your own BigQuery dataset |
| **Module 5: What's Next** | 20–30 min | Technical win criteria, POC planning |

_Talking points:_
- "Technical participants: you'll be running notebooks alongside everything I demo. Your job is to break it — ask edge case questions, try queries we haven't tested."
- "Business participants: your job is to identify the questions your analysts ask most, and tell us whether the agent gets them right. That's the real validation."

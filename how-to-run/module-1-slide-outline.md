# Module 1: Introduction — Slide Outline

**Duration:** 30–40 minutes
**Audience:** All participants (SE presents, mixed technical + business room)
**Goal:** Frame the problem, position Neo4j as the solution, establish success criteria, and transition to the lab

---

## Slide 1: Title

**"Text2SQL + Semantic Layer Workshop"**

_Suggested talking points:_
- "Today we're going to show you how to connect any LLM to your data warehouse in a way that actually works — and then you're going to run it yourself."
- "By the end of this session, you'll have a working agent that can answer natural language questions about your data. More importantly, you'll understand why the approach works and how it fits your architecture."

---

## Slide 2: Agenda

1. Logistics + Setup
2. Workshop Overview
3. Text2SQL + Semantic Layer Introduction
4. Success Criteria
5. Let's start hacking!
6. Closing / Summary

---

## Slide 3: Logistics + Setup

**Credentials / Logins needed:**
1. BQ Access
2. OpenAI Key
3. Neo4j Aura access

**Workshop:**
1. Clone github repo
2. Golden Dataset

_Talking points:_
- "Make sure everyone has credentials before we get started — raise your hand if anything is missing."
- "The Golden Dataset is the evaluation benchmark we'll use to measure accuracy improvement at the end of the workshop."

---

## Slide 4: Text2SQL — Customer's Problem _(TODO for SE: customise before the workshop)_

> **Prepare a custom slide to recap this customer's specific situation:**
> - **Pain point:** What is the customer trying to do with natural language querying?
> - **Limitations:** What's failing with their current Text2SQL approach?

_Talking points:_
- "We've heard [customer name] is running into [pain point X]."
- "Your current approach of [Y] is hitting the wall because [Z]."
- "Let's talk about why this problem is hard in production, and how a semantic layer changes the equation."

---

## Slide 5: Text2SQL Challenges — Production Realities

**Headline:** Traditional Text2SQL approaches struggle in real-world enterprise environments

**Three root causes:**

- **Fragmented Landscapes:** Data lives in disparate silos, warehouses, and lakes.
- **Context Window Limits:** Massive schemas lead to high costs ($$$) and slow inference.
- **Hallucinations:** LLMs guess relationships when metadata is missing or ambiguous.

_Rhetorical close:_ "How can a semantic layer overcome these barriers?"

_Talking points:_
- "Even well-funded teams hit all three of these. It's not a tooling problem — it's a structural problem."
- "Context window costs compound fast: if you're passing 20,000 tokens of DDL on every query at scale, that's a meaningful line item."
- "Hallucinations are the silent killer — the SQL runs, the query returns results, but the join was wrong."

---

## Slide 6: Text2SQL Challenges — Here's What You're Facing in Production _(TO CUSTOMISE)_

> **Fill in the customer's real numbers before the workshop:**

1. **Accuracy Gap**
   - Baseline Accuracy: `<insert e.g. 75%>`
   - The Issue: Queries involving more than 2 JOINs or non-obvious foreign keys are failing.
   - Impact: Users lose trust in the Agent.

2. **The Context Burden (The "Token Tax")**
   - Current Prompt Size: `<insert e.g. 18,000 tokens>`
   - The Issue: Passing the entire database schema (DDL) every time is cost-prohibitive.
   - Impact: High OpenAI/Anthropic bills and slower response times.

3. **Latency & Performance**
   - Baseline Latency: `<insert e.g. 5.2s>`
   - The Issue: Long prompts = Long Time to First Token.
   - Impact: Poor UX for real-time data exploration.

_Talking points:_
- "These aren't hypothetical — we measured [X, Y, Z] in your environment / similar customer."
- "The semantic layer addresses all three simultaneously."

---

## Slide 7: What Is a Semantic Layer?

**Captures _how data relates_ — connecting databases, tables, columns, and other metadata into an explicit, traversable graph**

**What it does:**
- Maps relationships across data sources
- Improves holistic understanding of the data landscape
- Improves query accuracy by providing structured context instead of raw schema dumps
- Reduces context window overhead by providing only relevant schema components

**High Level Benefits:**
- Decreased hallucinations
- Decreased token counts
- Decreased processing costs
- Increased query accuracy

_Diagram: Three databases (A, B, C) → Metadata → Semantic Layer (Neo4j) → Context → Agent_

_Talking points:_
- "The key word is _traversable_. This isn't a document store — it's a graph you can walk at query time."
- "When the agent asks 'what tables are relevant to sales by category?', the graph traversal finds the join path, not just matching text."

---

## Slide 8: When to Use a Semantic Layer?

**Signals that you need one:**

- Need to improve query generation tasks
- Agent needs to access many disparate data systems
- High hallucination rates
- Complex or large database schemas being passed in agent context
- Want / need to keep source data in original location
- Underlying use cases not necessarily graph-based
- Unreliable data documentation

_Talking points:_
- "If you're nodding at three or more of these, a semantic layer isn't optional — it's the architecture."
- "The 'keep source data in original location' point is key for data sovereignty and compliance requirements."

---

## Slide 9: Neo4j Semantic Layer Benefits

**Three capabilities that differentiate Neo4j:**

1. **Relationships are first-class citizens**
   - Persist data connections explicitly
   - FK relationships stored as graph edges, not DDL text

2. **Vector + graph search**
   - Advanced context retrieval: semantic similarity _plus_ relationship traversal
   - Find relevant columns by meaning, return the entire join path

3. **Graph Data Science enrichment**
   - Enrich existing metadata and discover new connections
   - Link business terminology, query logs, and documentation into the same graph

_Talking points:_
- "Vector search alone gives you columns. Graph traversal gives you tables. Together they give you a complete, accurate SQL context."

---

## Slide 10: Major Pain Points Addressed

| Pain Point | What Neo4j Provides |
|------------|---------------------|
| **Complex Data Schemas** — massive data systems with complex relationships | Structured graph that makes relationships explicit and traversable |
| **Lagging Data Catalogs** — single source of truth, undocumented data assets | Live, enrichable graph that can ingest from Dataplex, Alation, query logs |
| **Poor Data Understanding** — democratize data access, discover data connections | Business terminology linked to technical columns via `BusinessTerm` nodes |

---

## Slide 11: Supported Solutions

**Three production patterns enabled by the semantic layer:**

1. **Zero Data Copy**
   - Metadata-only graph — real data remains in source
   - No compliance or governance risk from data movement

2. **Complex Query Routing**
   - Intelligent database selection across multiple data systems
   - Query federation planning

3. **Enhanced Text2Query**
   - Intelligent schema retrieval via semantic + graph search
   - Few-shot examples stored in graph for improved SQL generation

---

## Slide 12: Semantic Layer Architecture

**Show the full architecture diagram:**

```
Metadata Sources                    Semantic Layer         Agent Layer
─────────────────                   ──────────────         ───────────
Query Logs          ──────────────► Neo4j              ◄──► Context MCP ◄──► Embedding Model
                                    (graph + vectors)
Data Catalogs       ──────────────►                    ◄──► Context MCP ◄──► LLM ◄──► Agent
(BigQuery, Alation,
 AWS Glue, ...)

Databases /         ◄────────────────────────────────────── Query MCP  ◄──► Agent
Data Warehouses
(BigQuery, Databricks,
 Snowflake, Neo4j, ...)
```

_Talking points:_
- "The semantic layer sits in the middle — it ingests metadata from wherever it lives, and exposes it to the agent via two MCP tools: a Context MCP for schema retrieval, and a Query MCP for SQL execution."
- "The agent never touches your production data directly for metadata — it queries the graph. Execution goes via the Query MCP to the source database."
- "This architecture works regardless of which LLM you use. MCP is an open standard."
- "In today's workshop we're using BigQuery as the data source, but the pattern applies to Snowflake, Databricks, or any other warehouse."

---

## Slide 13: Success Criteria

**The three metrics we'll measure:**

1. **Increasing baseline accuracy** _(prioritise this)_
   - Semantic layer context retrieval vs. full DDL dump
   - Measured against the Golden Dataset

2. **Trim context window → save cost $$**
   - Tokens per query: with vs. without semantic layer
   - Direct impact on OpenAI/Anthropic spend

3. **Latency**
   - Time to first token: long prompts = slow inference
   - Semantic retrieval reduces prompt size, reducing latency

_Talking points:_
- "We'll run the evaluation script at the end of the workshop and show you these numbers against your baseline."

---

## Slide 14: Metric Components

**Moving from "How to Calculate" to "How to Understand"**

_How to Understand:_
- How do analysts understand the metric?
- What follow-up questions are required?
- What signals require action?
- What actions are possible?

_Components:_
- Rules of application
- Comparison boundaries
- Allowed actions

_Talking points:_
- "The goal isn't just SQL accuracy — it's whether the agent helps analysts make better decisions. That requires the graph to understand business terms, not just column names."
- "This is why Module 3 (Data Catalogue Enrichment) matters: linking business terminology to technical schema is what enables the agent to reason about metrics the way your analysts do."

---

## Slide 15: Live Teaser — Let's Start Hacking!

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

## Slide 16: Session Agenda

| Module | Time | What You'll Do |
|--------|------|----------------|
| **Module 2: Text2SQL Lab** | 60–75 min | Run the ETL, build the graph, ask questions |
| **Module 3: Data Catalogue Enrichment** | 30–45 min | Add business terms, re-run with richer context |
| **Module 4: Your Data** *(optional)* | 20–30 min | Point the agent at your own BigQuery dataset |
| **Module 5: Closing** | 20–30 min | Evaluation results, accuracy vs. baseline, next steps |

_Talking points:_
- "Technical participants: you'll be running notebooks alongside everything I demo. Your job is to break it — ask edge case questions, try queries we haven't tested."
- "Business participants: your job is to identify the questions your analysts ask most, and tell us whether the agent gets them right. That's the real validation."

---

## Closing Notes (Module 5)

At the end of the workshop, show the evaluation script output:
- **Baseline vs. semantic-layer agent accuracy** — highlight accuracy improvements
- **% of context reduced** → $$$ saved (token count before vs. after)
- Tie results back to the success criteria agreed with the customer at the start

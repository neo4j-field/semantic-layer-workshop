# Module 1: Introduction

## The Problem

Large language models are poor at generating SQL out of the box. They don't know your schema, your join conditions, or your business terminology — so they hallucinate table names, use the wrong columns, and fail silently on multi-table queries.

The core issue: the LLM needs to understand your data **before** it writes SQL.

## The Solution: A Semantic Layer in Neo4j

A semantic layer is a graph that describes your data warehouse — tables, columns, foreign key relationships, and business terminology — in a form the LLM can search and reason over.

At query time:
1. The agent embeds the user's question and runs a vector similarity search against the Neo4j graph
2. Neo4j returns the most relevant tables and columns, along with their join paths
3. The LLM generates SQL using only the relevant schema — no hallucination required
4. The SQL is executed against BigQuery and the result is returned

## Why Graph?

A flat list of tables and column descriptions (vector RAG) finds similar columns but loses structural information. A graph preserves:

- **Foreign key relationships** — exact join paths between tables
- **Business terminology** — `BusinessTerm` nodes linked to the columns they map to
- **Hierarchy** — `Database → Schema → Table → Column` for scoped search

This is the difference between "these columns sound relevant" and "here is the exact JOIN path to answer this question."

## Architecture

```
BigQuery                    Neo4j (Semantic Layer)
──────────                  ──────────────────────
INFORMATION_SCHEMA   →ETL→  Database
table descriptions          └── Schema
column descriptions             └── Table
foreign keys                        └── Column ←── BusinessTerm
                                        │
                                    REFERENCES
                                        │
                                    Column (target)

At query time:
  User question → embedding → vector search → TableContext → LLM → SQL → BigQuery
```

## What's Next

Module 2 builds this graph from the ACME Corp dataset step by step.

→ [Module 2: Build the Semantic Layer](../module-2/README.md)

# Module 3: Run an Agent with the Semantic Layer

## What You'll Do

Connect Claude Desktop (or any MCP-compatible application) to the semantic layer built in Module 2. Ask natural language questions about the ACME Corp dataset and observe how the agent uses Neo4j to find the right tables before generating SQL.

## Prerequisites

- Semantic layer graph built and accessible (Module 2 complete)
- Claude Desktop or other MCP application installed

## MCP Configuration

At least two MCP servers are needed:

* Semantic layer context retrieval MCP server
* Query execution MCP server

Add both to your MCP configuration file. Below is the Claude Desktop configuration.

```json
{
  "mcpServers": {
    "neocarta": {
      "command": "uvx",
      "args": [
        "--from",
        "neocarta[mcp]@0.3.0",
        "neocarta-mcp"
      ],
      "env": {
        "NEO4J_URI": "bolt://localhost:7687",
        "NEO4J_USERNAME": "neo4j",
        "NEO4J_PASSWORD": "your-password",
        "NEO4J_DATABASE": "neo4j",
        "OPENAI_API_KEY": "sk-...",
        "EMBEDDING_MODEL": "text-embedding-3-small",
        "EMBEDDING_DIMENSIONS": "768"
      }
    },
    "bigquery": {
      "command": "npx",
      "args": ["-y", "@toolbox-sdk/server", "--prebuilt", "bigquery", "--stdio"],
      "env": {
        "BIGQUERY_PROJECT": "your-gcp-project-id"
      }
    }
  }
}
```

Replace all placeholder values with your credentials, then restart your application.

## Exploring the ACME Dataset

Once connected, try these questions. Watch the tool traces to see how the semantic layer is informing query generation.

TODO: need to generate example questions

## What's Next

Try loading your own schema in Module 4.

→ [Module 4: Bring Your Own Data](../module-4/README.md)
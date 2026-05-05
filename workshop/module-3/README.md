# Run an Agent with The Semantic Layer

We will use the neocarta MCP server to connect our agent to the semantic layer built in module 2. This MCP server is built to be compatible with the graph data model implemented in the neocarta library.

## Prerequisites
* Semantic layer graph built (module 2)
* MCP compatible application accessible (Claude Desktop, Cursor IDE, ...)

## MCP

At least two MCP servers are required for semantic layer applications:
* Semantic layer context retrieval MCP server
* Query execution MCP server

We will be using the neocarta MCP server to retrieve context from our semantic layer and the Google BigQuery MCP server to execute queries.

The below MCP configuration shows how we can add these servers to our agentic application.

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
      "args": ["-y","@toolbox-sdk/server","--prebuilt","bigquery","--stdio"],
      "env": {
          "BIGQUERY_PROJECT": "placeholder-project"
      }
    },
  }
}
```

Please copy the provided MCP configuration into the appropriate location for your application. 
Replace the environment variables with your connection credentials and configuration settings.

Once this is complete you may open your application of choice and explore the Acme dataset with your agent.

## Exploring Acme Dataset

...
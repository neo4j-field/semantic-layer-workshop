# Run Agent with Semantic Layer

We will use the `neocarta` MCP server to connect our agent to the semantic layer built in module 2. This MCP server is built to be compatible with the graph data model implemented in the `neocarta` library.

## Prerequisites
* Semantic layer graph built (module 2)
* MCP compatible application accessible (Claude Desktop)

## MCP

To connect the `neocarta-mcp` server to your application, add the following entry to the MCP configuration file:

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
    }
  }
}
```
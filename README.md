# MCP Server + Kong Gateway

Simple MCP Server setup with Kong API Gateway.

## Architecture
```
Client → Kong Gateway (8080)/mcp-server/mcp1 → MCP Server (8000)
```

## Quick Start

```bash
# Start everything
docker-compose up -d

# Check if everything is running
docker-compose ps
```

## MCP Client Configuration

### Cursor (or other HTTP clients)
```json
{
  "mcpServers": {
    "mcp-kong-server": {
      "url": "http://localhost:8080/mcp-server/mcp1"
    }
  }
}
```

## URLs
- **MCP via Kong**: http://localhost:8080/mcp-server/mcp1/
- **Kong Admin**: http://localhost:8001/
- **MCP Direct**: http://localhost:8000/ (dev)

## Testing (Optional)

```bash
# Test Kong Admin
curl http://localhost:8001/

# Test MCP directly (dev)
curl http://localhost:8000/
```

## Available Tools

1. `greet(name)` - Simple greeting
2. `calculate(operation, a, b)` - Math operations (add, subtract, multiply, divide)
3. `text_utils(operation, text, value)` - Text utilities (uppercase, lowercase, reverse, replace, count)
4. `timestamp_utils(operation, format_str)` - Date/time operations (current, timestamp, iso, date, time)
5. `random_generator(operation, min_val, max_val, length)` - Random generators (number, float, string, uuid, choice)
6. `get_version(package)` - Version of installed packages (mcp, fastmcp)
7. `get_protocol_info()` - MCP protocol information

## Logs and Debugging

```bash
# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Rebuild after changes
docker-compose up --build -d
```

## Stop

```bash
docker-compose down
```
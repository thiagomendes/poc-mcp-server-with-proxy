import os
import random
import datetime
import time
from fastmcp import FastMCP

server_name = os.getenv("MCP_SERVER_NAME", "My MCP Server")
mcp = FastMCP(server_name)

@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}!"

@mcp.tool
def calculate(operation: str, a: float, b: float) -> float:
    """Perform basic math operations: add, subtract, multiply, divide"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    else:
        raise ValueError("Supported operations: add, subtract, multiply, divide")

@mcp.tool
def text_utils(operation: str, text: str, value: str = "") -> str:
    """Text utility operations: uppercase, lowercase, reverse, replace, count"""
    if operation == "uppercase":
        return text.upper()
    elif operation == "lowercase":
        return text.lower()
    elif operation == "reverse":
        return text[::-1]
    elif operation == "replace":
        if not value:
            raise ValueError("Replace operation requires 'value' parameter with format 'old,new'")
        parts = value.split(",", 1)
        if len(parts) != 2:
            raise ValueError("Replace value must be in format 'old,new'")
        return text.replace(parts[0], parts[1])
    elif operation == "count":
        return str(len(text))
    else:
        raise ValueError("Supported operations: uppercase, lowercase, reverse, replace, count")

@mcp.tool
def timestamp_utils(operation: str, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """DateTime operations: current, format, timestamp"""
    now = datetime.datetime.now()
    
    if operation == "current":
        return now.strftime(format_str)
    elif operation == "timestamp":
        return str(int(now.timestamp()))
    elif operation == "iso":
        return now.isoformat()
    elif operation == "date":
        return now.strftime("%Y-%m-%d")
    elif operation == "time":
        return now.strftime("%H:%M:%S")
    else:
        raise ValueError("Supported operations: current, timestamp, iso, date, time")

@mcp.tool
def random_generator(operation: str, min_val: int = 1, max_val: int = 100, length: int = 10) -> str:
    """Random value generators: number, string, choice, uuid"""
    if operation == "number":
        return str(random.randint(min_val, max_val))
    elif operation == "float":
        return str(random.uniform(min_val, max_val))
    elif operation == "string":
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        return ''.join(random.choice(chars) for _ in range(length))
    elif operation == "uuid":
        import uuid
        return str(uuid.uuid4())
    elif operation == "choice":
        choices = ["apple", "banana", "cherry", "date", "elderberry"]
        return random.choice(choices)
    else:
        raise ValueError("Supported operations: number, float, string, uuid, choice")

@mcp.tool
def get_version(package: str = "fastmcp") -> str:
    """Get version of installed packages (mcp, fastmcp)"""
    try:
        if package == "fastmcp":
            import fastmcp
            return getattr(fastmcp, '__version__', 'unknown')
        elif package == "mcp":
            import mcp
            return getattr(mcp, '__version__', 'unknown')
        else:
            return f"Package '{package}' not supported"
    except ImportError:
        return f"Package '{package}' not found"

@mcp.tool
def get_protocol_info() -> str:
    """Get MCP protocol version information"""
    try:
        import mcp as mcp_module
        latest = mcp_module.types.LATEST_PROTOCOL_VERSION
        default = mcp_module.types.DEFAULT_NEGOTIATED_VERSION
        
        try:
            import fastmcp
            fastmcp_version = getattr(fastmcp, '__version__', 'unknown')
        except:
            fastmcp_version = 'unknown'
            
        try:
            import mcp
            mcp_version = getattr(mcp, '__version__', 'unknown')
        except:
            mcp_version = 'unknown'
        
        return f"Latest Protocol: {latest}, Default Negotiated: {default}, MCP: {mcp_version}, FastMCP: {fastmcp_version}"
    except Exception as e:
        return f"Error getting protocol info: {str(e)}"

if __name__ == "__main__":
    port = int(os.getenv("MCP_PORT", 8000))
    host = os.getenv("MCP_HOST", "localhost")
    mcp.run(transport="http", port=port, host=host)
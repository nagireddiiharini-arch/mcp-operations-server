"""MCP server: safe, read-only AI access to operations data.

Run:  python -m app.server
Any MCP client (Claude, ChatGPT, an IDE) can then call these tools.
"""

from mcp.server.mcpserver import MCPServer

from app import tools

mcp = MCPServer("operations-server")


@mcp.tool()
def get_inventory(sku: str) -> dict:
    """Look up stock level, bin and reorder status for one SKU."""
    return tools.get_inventory(sku)


@mcp.tool()
def list_low_stock() -> list[dict]:
    """List every SKU currently below its reorder point."""
    return tools.list_low_stock()


@mcp.tool()
def get_order_status(order_id: str) -> dict:
    """Get status and ETA for one customer order by ID."""
    return tools.get_order_status(order_id)


@mcp.tool()
def list_open_tickets(priority: str | None = None) -> list[dict]:
    """List open support tickets, optionally filtered by priority."""
    return tools.list_open_tickets(priority)


if __name__ == "__main__":
    mcp.run()

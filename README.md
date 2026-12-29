# MCP Operations Server

## The problem
AI assistants are only useful at work if they can reach real company
data, and dangerous if they can change it. Teams need a safe,
standard way to give an assistant read access to operations systems.

## What I am building
A Model Context Protocol (MCP) server that exposes operations data
as tools any MCP client can call: inventory lookup, low-stock list,
order status, and open support tickets. Read-only by design. The
assistant can look, never touch.

## Status
Version 1 working: four read-only tools over synthetic demo data,
registered on an MCP server, with tests. Next step is swapping the
JSON file for a real database or ERP API behind the same tools, plus
authentication and audit logging.

## Tech
Python, Model Context Protocol (MCP), PyTest

## Tools
- `get_inventory(sku)`: stock, bin, and reorder status for one SKU
- `list_low_stock()`: every SKU below its reorder point
- `get_order_status(order_id)`: status and ETA for one order
- `list_open_tickets(priority)`: open tickets, optional priority filter

## Run it locally
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.server
```
Then connect any MCP client to the server and ask, for example:
"Which SKUs are below reorder point?" or "Where is order ORD-5003?"

## Run the tests
```
python -m pytest
```

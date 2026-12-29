"""Read-only operations tools.

Pure functions over synthetic demo data. The MCP server in server.py
exposes these to AI assistants. Read-only by design: an assistant can
look things up, never change stock, orders or tickets.
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "operations.json"


def _load() -> dict:
    return json.loads(DATA_FILE.read_text())


def get_inventory(sku: str) -> dict:
    for item in _load()["inventory"]:
        if item["sku"].lower() == sku.strip().lower():
            return {**item, "below_reorder_point": item["units"] < item["reorder_point"]}
    return {"error": f"No inventory found for SKU {sku}"}


def list_low_stock() -> list[dict]:
    return [
        {**item, "below_reorder_point": True}
        for item in _load()["inventory"]
        if item["units"] < item["reorder_point"]
    ]


def get_order_status(order_id: str) -> dict:
    for order in _load()["orders"]:
        if order["order_id"].lower() == order_id.strip().lower():
            return order
    return {"error": f"No order found with ID {order_id}"}


def list_open_tickets(priority: str | None = None) -> list[dict]:
    tickets = [t for t in _load()["tickets"] if t["status"] == "open"]
    if priority:
        tickets = [t for t in tickets if t["priority"] == priority.lower()]
    return tickets

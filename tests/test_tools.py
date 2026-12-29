from app.tools import get_inventory, get_order_status, list_low_stock, list_open_tickets


def test_inventory_lookup():
    result = get_inventory("SKU-1001")
    assert result["units"] == 340
    assert result["below_reorder_point"] is False


def test_unknown_sku_errors_cleanly():
    assert "error" in get_inventory("SKU-9999")


def test_low_stock_lists_only_below_reorder():
    skus = [item["sku"] for item in list_low_stock()]
    assert skus == ["SKU-1002"]


def test_order_status():
    assert get_order_status("ORD-5003")["status"] == "delayed"


def test_open_tickets_filter_by_priority():
    high = list_open_tickets("high")
    assert [t["ticket_id"] for t in high] == ["TKT-201"]
    assert len(list_open_tickets()) == 2

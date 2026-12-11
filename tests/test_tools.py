import json

from support_agent.harness import ToolContext
from support_agent.store import StoreDB
from support_agent.tools import build_registry


def ctx(customer="C001"):
    return ToolContext(db=StoreDB().fork(), customer_id=customer)


def test_get_order_is_scoped_to_customer():
    reg = build_registry()
    assert "error" in json.loads(reg.execute("get_order", '{"order_id": "O1001"}', ctx("C002")))
    assert json.loads(reg.execute("get_order", '{"order_id": "O1001"}', ctx("C001")))["id"] == "O1001"


def test_invalid_args_are_returned_to_model_not_raised():
    out = json.loads(build_registry().execute("create_refund", '{"order_id": "O1001"}', ctx()))
    assert out["error"] == "invalid arguments"


def test_unknown_tool():
    assert "unknown tool" in build_registry().execute("nope", "{}", ctx())

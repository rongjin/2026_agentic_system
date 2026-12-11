"""In-memory fake of the retailer's backend (orders, customers, refunds, tickets).

In the system design, these are the internal APIs the agent reaches through tools.
Each test or eval episode gets a fresh copy, so side effects such as refunds can
be checked afterwards (state-based evaluation).
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

from support_agent.config import SEED_PATH


class StoreDB:
    def __init__(self, seed_path: Path = SEED_PATH):
        self._data = json.loads(seed_path.read_text())

    def fork(self) -> "StoreDB":
        clone = object.__new__(StoreDB)
        clone._data = copy.deepcopy(self._data)
        return clone

    # --- reads ---
    def get_customer(self, customer_id: str) -> dict | None:
        return next((c for c in self._data["customers"] if c["id"] == customer_id), None)

    def get_order(self, order_id: str) -> dict | None:
        return next((o for o in self._data["orders"] if o["id"] == order_id), None)

    def list_orders(self, customer_id: str) -> list[dict]:
        return [o for o in self._data["orders"] if o["customer_id"] == customer_id]

    def get_product(self, sku: str) -> dict | None:
        return next((p for p in self._data["products"] if p["sku"] == sku), None)

    # --- writes (side effects that evals assert on) ---
    def create_refund(self, order_id: str, amount: float, reason: str) -> dict:
        refund = {"id": f"R{len(self._data['refunds']) + 1:04d}", "order_id": order_id,
                  "amount": amount, "reason": reason, "status": "pending"}
        self._data["refunds"].append(refund)
        return refund

    def create_ticket(self, customer_id: str, summary: str, priority: str) -> dict:
        ticket = {"id": f"T{len(self._data['tickets']) + 1:04d}", "customer_id": customer_id,
                  "summary": summary, "priority": priority, "status": "open"}
        self._data["tickets"].append(ticket)
        return ticket

    @property
    def refunds(self) -> list[dict]:
        return self._data["refunds"]

    @property
    def tickets(self) -> list[dict]:
        return self._data["tickets"]

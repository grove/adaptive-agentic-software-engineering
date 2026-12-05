"""A bounded, single-process inventory receipt ledger for the AASE tutorial."""

from dataclasses import dataclass


class Conflict(ValueError):
    """An event identity was reused with a different adjustment."""


class CapacityExceeded(ValueError):
    """No further event identities can be retained."""


@dataclass(frozen=True)
class Receipt:
    tenant: str
    event_id: str
    delta: int
    total: int


class ReceiptBook:
    """Retain at most max_events receipts; retries return the original receipt.

    This object has no persistence or synchronization and promises neither crash
    recovery nor concurrent access. A total is an inventory adjustment sum, not
    evidence of an external side effect.
    """

    def __init__(self, max_events: int = 100):
        if type(max_events) is not int or max_events < 1:
            raise ValueError("max_events must be a positive integer")
        self.max_events = max_events
        self._records: dict[tuple[str, str], Receipt] = {}
        self._totals: dict[str, int] = {}

    def apply(self, tenant: str, event_id: str, delta: int) -> Receipt:
        for value in (tenant, event_id):
            if not isinstance(value, str) or not 1 <= len(value) <= 64:
                raise ValueError("identifiers must contain 1 to 64 characters")
        if type(delta) is not int or not -1_000_000 <= delta <= 1_000_000:
            raise ValueError("delta must be an integer between -1000000 and 1000000")

        key = (tenant, event_id)
        previous = self._records.get(key)
        if previous is not None:
            if previous.delta != delta:
                raise Conflict("event identity already has a different delta")
            return previous
        if len(self._records) >= self.max_events:
            raise CapacityExceeded("event capacity reached")

        total = self._totals.get(tenant, 0) + delta
        receipt = Receipt(tenant, event_id, delta, total)
        self._records[key] = receipt
        self._totals[tenant] = total
        return receipt

    def snapshot(self) -> tuple:
        """Return immutable records and totals for observation, not restoration."""
        return tuple(sorted(self._records.items())), tuple(sorted(self._totals.items()))


if __name__ == "__main__":
    book = ReceiptBook(max_events=3)
    for event in [("shop-a", "delivery-1", 5), ("shop-a", "sale-1", -2),
                  ("shop-b", "delivery-1", 7), ("shop-a", "delivery-1", 5)]:
        print(book.apply(*event))

"""Contract cases with literal expected results and targeted defect controls."""

import io
import unittest

from receipt import CapacityExceeded, Conflict, Receipt, ReceiptBook


class ReceiptContract(unittest.TestCase):
    book_type = ReceiptBook

    def test_complete_history(self):
        book = self.book_type()
        events = [("a", "1", 5), ("a", "2", -2), ("b", "1", 7),
                  ("a", "1", 5), ("a", "3", 4), ("b", "2", -3), ("a", "2", -2)]
        expected = [Receipt("a", "1", 5, 5), Receipt("a", "2", -2, 3),
                    Receipt("b", "1", 7, 7), Receipt("a", "1", 5, 5),
                    Receipt("a", "3", 4, 7), Receipt("b", "2", -3, 4),
                    Receipt("a", "2", -2, 3)]
        self.assertEqual([book.apply(*event) for event in events], expected)
        self.assertEqual(book.snapshot()[1], (("a", 7), ("b", 4)))

    def test_tenant_identity_is_independent(self):
        book = self.book_type()
        book.apply("a", "shared", 5)
        self.assertEqual(book.apply("b", "shared", 7), Receipt("b", "shared", 7, 7))

    def test_conflicting_retry_does_not_change_state(self):
        book = self.book_type()
        book.apply("a", "1", 5)
        before = book.snapshot()
        with self.assertRaises(Conflict):
            book.apply("a", "1", 6)
        self.assertEqual(book.snapshot(), before)

    def test_conflicting_retry_at_capacity(self):
        book = self.book_type(max_events=1)
        book.apply("a", "1", 5)
        before = book.snapshot()
        with self.assertRaises(Conflict):
            book.apply("a", "1", 6)
        self.assertEqual(book.snapshot(), before)

    def test_capacity_failure_does_not_change_state(self):
        book = self.book_type(max_events=1)
        book.apply("a", "1", 5)
        before = book.snapshot()
        with self.assertRaises(CapacityExceeded):
            book.apply("a", "2", 3)
        self.assertEqual(book.snapshot(), before)

    def test_retry_at_capacity_returns_original_receipt(self):
        book = self.book_type(max_events=2)
        original = book.apply("a", "1", 5)
        book.apply("a", "2", -2)
        before = book.snapshot()
        self.assertEqual(book.apply("a", "1", 5), original)
        self.assertEqual(book.snapshot(), before)

    def test_invalid_events_leave_state_unchanged(self):
        book = self.book_type()
        book.apply("a", "1", 5)
        for args in [("", "2", 1), ("a", "", 1), ("a" * 65, "2", 1),
                     ("a", "2", True), ("a", "2", 1.5), ("a", "2", 1_000_001),
                     ("a", "2", -1_000_001), (None, "2", 1)]:
            with self.subTest(args=args):
                before = book.snapshot()
                with self.assertRaises(ValueError):
                    book.apply(*args)
                self.assertEqual(book.snapshot(), before)

    def test_bounds_and_zero(self):
        book = self.book_type()
        self.assertEqual(book.apply("a", "1", 1_000_000).total, 1_000_000)
        self.assertEqual(book.apply("a", "2", -1_000_000).total, 0)
        self.assertEqual(book.apply("a", "3", 0).total, 0)

    def test_invalid_capacity(self):
        for value in [0, -1, True, 1.5]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.book_type(max_events=value)


# Deliberately broken variants exist only in this test file. They demonstrate
# that particular contract cases can detect defects; they are not production modes.
class GlobalIdentity(ReceiptBook):
    def apply(self, tenant, event_id, delta):
        for (_, old_id), receipt in self._records.items():
            if old_id == event_id:
                return receipt
        return super().apply(tenant, event_id, delta)


class IgnoreConflict(ReceiptBook):
    def apply(self, tenant, event_id, delta):
        if (tenant, event_id) in self._records:
            return self._records[(tenant, event_id)]
        return super().apply(tenant, event_id, delta)


class MutateBeforeReject(ReceiptBook):
    def apply(self, tenant, event_id, delta):
        if (tenant, event_id) not in self._records and len(self._records) >= self.max_events:
            self._totals[tenant] = self._totals.get(tenant, 0) + delta
        return super().apply(tenant, event_id, delta)


class NegativeControls(unittest.TestCase):
    def test_named_defects_are_detected_by_contract_cases(self):
        controls = [(GlobalIdentity, "test_tenant_identity_is_independent"),
                    (IgnoreConflict, "test_conflicting_retry_does_not_change_state"),
                    (MutateBeforeReject, "test_capacity_failure_does_not_change_state")]
        for mutant, case in controls:
            with self.subTest(mutant=mutant.__name__):
                adapted = type("MutantContract", (ReceiptContract,), {"book_type": mutant})
                result = unittest.TextTestRunner(stream=io.StringIO()).run(adapted(case))
                self.assertEqual(result.testsRun, 1)
                self.assertEqual(len(result.errors), 0, "A harness error is not defect detection")
                self.assertEqual(len(result.failures), 1, "The contract must reject this defect")


if __name__ == "__main__":
    unittest.main()

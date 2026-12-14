import unittest
from decimal import Decimal

from transfers import TransferError, validate_transfer


class ValidateTransferTests(unittest.TestCase):
    def test_valid_transfer(self):
        self.assertTrue(
            validate_transfer(Decimal("250.00"), "1001", "2002", Decimal("0"))
        )

    def test_rejects_negative_amount(self):
        with self.assertRaises(TransferError):
            validate_transfer(Decimal("-5.00"), "1001", "2002", Decimal("0"))

    def test_rejects_same_account(self):
        with self.assertRaises(TransferError):
            validate_transfer(Decimal("50.00"), "1001", "1001", Decimal("0"))


if __name__ == "__main__":
    unittest.main()

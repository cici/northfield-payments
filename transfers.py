"""Transfer validation for Northfield Community Bank (fictional demo).

All accounts and amounts in this repo are synthetic.
"""
from decimal import Decimal

DAILY_LIMIT = Decimal("10000.00")


class TransferError(ValueError):
    """Raised when a transfer fails validation."""


def validate_transfer(amount, from_account, to_account, sent_today):
    """Validate an outgoing transfer.

    amount       -- Decimal amount of this transfer
    from_account -- source account number (string)
    to_account   -- destination account number (string)
    sent_today   -- Decimal total the customer already sent today
    """
    if amount <= 0:
        raise TransferError("Amount must be positive")
    if from_account == to_account:
        raise TransferError("Cannot transfer to the same account")
    # TODO(BANK-142): enforce the daily transfer limit
    return True

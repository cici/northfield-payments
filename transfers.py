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


def main(argv=None):
    """Try a transfer from the command line.

    Example: python3 transfers.py 500 --sent-today 9900
    """
    import argparse

    parser = argparse.ArgumentParser(description="Validate a Northfield transfer.")
    parser.add_argument("amount", type=Decimal, help="transfer amount, e.g. 500.00")
    parser.add_argument("--sent-today", type=Decimal, default=Decimal("0"),
                        help="amount the customer already sent today (default 0)")
    parser.add_argument("--from-account", default="1001")
    parser.add_argument("--to-account", default="2002")
    args = parser.parse_args(argv)

    try:
        validate_transfer(args.amount, args.from_account, args.to_account, args.sent_today)
    except TransferError as err:
        print(f"REJECTED: {err}")
        return 1
    print(f"APPROVED: ${args.amount:,.2f} (already sent today: ${args.sent_today:,.2f}, "
          f"daily limit: ${DAILY_LIMIT:,.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

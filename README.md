# Northfield Payments (demo)

A tiny transfer-validation module for a fictional regional bank, used to demo Coder.
All data is synthetic.

## Try a transfer

    python3 transfers.py 500 --sent-today 9900

Prints APPROVED or REJECTED with the reason. Options: --sent-today, --from-account, --to-account.

## Run the tests

    python3 -m unittest -v

## Open ticket

**BANK-142:** Reject any transfer that would take a customer over the $10,000 daily limit.
Fraud and compliance require it before the next release.

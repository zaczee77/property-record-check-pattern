# Demo: property record check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every property, address, and energy figure in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 record_demo.py

## What it does

1. It receives 10 invented property records, each with an identifier, an address, a borough, and an energy figure or none.
2. Intake rejects a duplicate item, a missing identifier, a missing address, and an unknown borough, which leaves 6 accepted records.
3. It marks each accepted record ready when an energy figure is present and needing data when it is not.
4. It reports ready for items 1, 2, 4, and 6, and needing data for items 3 and 5.
5. It files no record, and the records filed count stays at zero.

## Expected result

Six records are accepted and four are rejected, one for each named reason. Four records are ready and two need data. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Zeinloop product. It reads no live property data, contacts no city system, and files nothing on any system.

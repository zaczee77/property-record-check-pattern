# Property record check pattern

A pattern note and a small runnable reference demo for checking a property record before any compliance review begins. The pattern connects to Zeinloop, a real estate compliance SaaS by Nirmeet Rao built around New York City decarbonization data, taken from concept to MVP.

## The problem

A property counted twice looks like two separate buildings and can crowd out a real one. A property with no address cannot be located or matched to any filing. A property whose borough nobody defined cannot be grouped with the known boroughs on equal terms. Reviewing records built from unchecked inputs gives a worklist that looks complete and rests on nothing.

The fix is to check at intake, before any review is shown. A property record needs an identifier, an address, and a known borough. Accepted records are then marked ready when an energy figure is present and needing data when it is not. The check itself files nothing and changes nothing, so the review stays a review rather than an action.

## What the pattern requires

1. Every property record carries an identifier, an address, and a borough.
2. Intake rejects a record with no identifier as a missing identifier and a repeated identifier as a duplicate item.
3. Intake rejects a record with no address as a missing address.
4. Intake rejects a record whose borough is outside the known set as an unknown borough.
5. The known borough list is held in one place, so every record is judged against the same set.
6. An accepted record is marked ready when an energy figure is present and needing data when it is not.
7. Readiness is taken from accepted records only.
8. A rejected record is never marked ready and never fills a slot in the review.
9. No record is filed by this check at any point.
10. No record is changed by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented property records into the check. Six records are accepted and four are rejected for four named reasons. Four accepted records are marked ready and two are marked as needing data. It reports each status, and the records filed count stays at zero. All of its built in checks pass.

The docs folder holds the pattern note: why checking happens before review, why each property is counted once, and what the demo does and does not model.

## What this is not

This demo is not the Zeinloop product. It works on invented property records in memory only, reads no file from disk, and contacts no city system or filing service. A real system would add the steps this demo does not model, such as live property data, filing rules, and an actual review flow. None of those are modeled here. No metrics, users, or outcomes are claimed for Zeinloop, and no date is attached to the Zeinloop work itself.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao

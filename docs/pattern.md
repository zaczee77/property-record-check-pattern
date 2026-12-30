# Pattern note: check property records only after checking them

## Why checking happens before review

A review is only as sound as the records inside it. Checking identifier, address, and borough ahead of review puts the decision where it costs nothing, and leaves the review for records that can actually be located and grouped on equal terms.

## Why each property is counted once

A property with a repeated identifier would appear twice in one review and could take two worklist slots on paper. Intake keeps one entry per identifier, so each distinct property is reviewed exactly once.

## Why readiness is judged one way

Readiness means an energy figure is present for every accepted record in this pattern. Holding that rule in one place means a difference in status reflects a difference in the record, not a difference in how two entries happened to be judged.

## Why a rejected record is never marked ready

A record with no identifier cannot be tracked, and a record with a repeated identifier would be counted twice. A record with no address cannot be located. A record with a borough nobody defined cannot be placed in the known set. Naming the reason for each rejection lets the source fix the record and resubmit it, instead of the gap surfacing later as a missing property.

## Why the check files nothing

Checking is a separate step from reviewing and from filing. Filing has its own review and its own confirmation. Keeping the records filed count at zero makes that boundary explicit and keeps a planning demo from standing in for a filing flow it does not model.

## What the demo models

1. A property list with identifiers, addresses, boroughs, and energy figures.
2. A known borough list held in one place.
3. Intake checks for identifier presence, duplicates, address presence, and known borough.
4. One readiness rule applied to every accepted record.
5. A ready count and a needing data count taken from accepted records only.
6. A count of records filed, which stays at zero.

## What the demo does not model

1. Real property data. The demo uses invented records in memory only.
2. Filing rules. The demo models identifier, address, and borough only.
3. A filing decision. The demo checks records and files nothing.
4. Compliance advice. The demo encodes no recommendation for any building.

## Grounding

The pattern connects to Zeinloop, a real estate compliance SaaS by Nirmeet Rao built around New York City decarbonization data, taken from concept to MVP. No metrics, users, or outcomes are claimed for Zeinloop, and no date is attached to the Zeinloop work itself. The demo is framed as a reference demo only, and the properties, addresses, and energy figures in the demo are invented for illustration.

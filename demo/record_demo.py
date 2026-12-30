"""Property record check reference demo.

Plain Python, no external packages, no network calls.
Every property, address, and energy figure below is invented for illustration.
This checks records only and files nothing.
"""


KNOWN_BOROUGHS = ["Manhattan", "Brooklyn", "Queens", "Bronx", "Staten Island"]

SAMPLE_PROPERTIES = [
    {"id": "item 1", "address": "10 Main Street", "borough": "Manhattan", "energy": 120},
    {"id": "item 2", "address": "22 River Road", "borough": "Brooklyn", "energy": 90},
    {"id": "item 3", "address": "35 Hill Avenue", "borough": "Queens", "energy": None},
    {"id": "item 4", "address": "48 Park Place", "borough": "Bronx", "energy": 75},
    {"id": "item 5", "address": "51 Bay Street", "borough": "Staten Island", "energy": None},
    {"id": "item 6", "address": "67 Dock Road", "borough": "Manhattan", "energy": 60},
    {"id": "item 6", "address": "67 Dock Road", "borough": "Manhattan", "energy": 60},
    {"id": "", "address": "80 Elm Street", "borough": "Queens", "energy": 40},
    {"id": "item 9", "address": "", "borough": "Brooklyn", "energy": 55},
    {"id": "item 10", "address": "90 Broad Street", "borough": "Newark", "energy": 45},
]


def check_records(properties):
    accepted = []
    rejections = []
    seen_ids = set()

    for record in properties:
        record_id = record.get("id", "")
        if not record_id:
            rejections.append("missing identifier")
            continue
        if record_id in seen_ids:
            rejections.append("duplicate item")
            continue
        address = record.get("address", "")
        if not address:
            rejections.append("missing address")
            continue
        borough = record.get("borough", "")
        if borough not in KNOWN_BOROUGHS:
            rejections.append("unknown borough")
            continue
        seen_ids.add(record_id)
        status = "ready" if record.get("energy") is not None else "needs data"
        accepted.append({"id": record_id, "borough": borough, "status": status})

    ready = sum(1 for entry in accepted if entry["status"] == "ready")
    needs_data = sum(1 for entry in accepted if entry["status"] == "needs data")

    return {
        "received": len(properties),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "ready": ready,
        "needs_data": needs_data,
        "statuses": {entry["id"]: entry["status"] for entry in accepted},
        "records_filed": 0,
    }


def main():
    result = check_records(SAMPLE_PROPERTIES)

    print("Property record check reference demo")
    print("All sample properties, addresses, and energy figures are invented.")
    print(f"Properties received: {result['received']}")
    print(f"Properties accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for item_id in sorted(result["statuses"]):
        print(f"Status for {item_id}: {result['statuses'][item_id]}")
    print(f"Ready records: {result['ready']}")
    print(f"Records needing data: {result['needs_data']}")
    print(f"Records filed: {result['records_filed']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing address",
        "missing identifier",
        "unknown borough",
    ]
    assert result["ready"] == 4
    assert result["needs_data"] == 2
    assert result["statuses"] == {
        "item 1": "ready",
        "item 2": "ready",
        "item 3": "needs data",
        "item 4": "ready",
        "item 5": "needs data",
        "item 6": "ready",
    }
    assert result["records_filed"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()

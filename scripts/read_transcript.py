"""Print events from a downloaded Village transcript as JSON Lines."""

import argparse
import json
from datetime import date
from itertools import islice
from pathlib import Path

from aiv.transcripts import iter_events


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="path to village-transcript.json")
    parser.add_argument("--date", type=date.fromisoformat, help="village date (YYYY-MM-DD)")
    parser.add_argument("--type", dest="event_type", help="event type such as AGENT_TALK")
    parser.add_argument(
        "--limit", type=int, default=20, help="maximum events to print (default: 20)"
    )
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be at least 1")

    events = iter_events(
        args.path,
        date=args.date.isoformat() if args.date else None,
        event_type=args.event_type,
    )
    for event in islice(events, args.limit):
        print(json.dumps(event))


if __name__ == "__main__":
    main()

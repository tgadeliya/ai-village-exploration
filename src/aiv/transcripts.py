"""Stream the day records and events in a Village transcript export."""

from collections.abc import Iterator
from pathlib import Path
from typing import Any

import ijson


def iter_days(path: str | Path) -> Iterator[dict[str, Any]]:
    """Yield each day with its events, in the order stored in the transcript."""
    with Path(path).open("rb") as transcript:
        yield from ijson.items(transcript, "days.item", use_float=True)


def iter_events(
    path: str | Path, *, date: str | None = None, event_type: str | None = None
) -> Iterator[dict[str, Any]]:
    """Yield events, optionally filtering by village date and exact event type."""
    for day in iter_days(path):
        if date is not None and day["date"] != date:
            continue
        for event in day["events"]:
            if event_type is None or event["type"] == event_type:
                yield event
        if date is not None:
            return

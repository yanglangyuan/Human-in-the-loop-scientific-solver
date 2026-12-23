"""Store one immutable JSON file per research event. Python 3.9+, stdlib only."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import tempfile


def fail(message):
    raise ValueError(message)


def check_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", value):
        fail("Use 1-80 ASCII letters, digits, underscores or hyphens for IDs.")
    return value


def validate(event):
    if not isinstance(event, dict):
        fail("Expected one JSON object.")
    check_id(event.get("id"))
    if event.get("kind") not in ("plan", "result", "failure", "revision", "decision"):
        fail("Unknown event kind.")
    required = ["question", "scope", "prediction", "next"]
    if event["kind"] != "plan":
        required += ["evidence", "verdict"]
        check_id(event.get("parent"))
    elif "parent" in event:
        check_id(event["parent"])
    for key in required:
        if not isinstance(event.get(key), str) or not event[key].strip():
            fail("Missing text field: " + key)


def read_events(folder):
    events = {}
    if not folder.is_dir():
        fail("Journal directory does not exist.")
    for path in folder.glob("event-*.json"):
        event = json.loads(path.read_text(encoding="utf-8-sig"))
        validate(event)
        if path.name != "event-" + event["id"] + ".json" or "recorded_utc" not in event:
            fail("Invalid journal file: " + str(path))
        events[event["id"]] = event
    for event in events.values():
        seen = set()
        while "parent" in event:
            parent = event["parent"]
            if parent not in events or parent in seen:
                fail("Missing or cyclic parent: " + parent)
            seen.add(parent)
            event = events[parent]
    return events


def append_event(folder, event):
    validate(event)
    folder.mkdir(parents=True, exist_ok=True)
    events = read_events(folder)
    if "parent" in event and event["parent"] not in events:
        fail("Unknown parent: " + event["parent"])
    target = folder / ("event-" + event["id"] + ".json")
    if event["id"] in events:
        existing = dict(events[event["id"]])
        existing.pop("recorded_utc")
        if existing == event:
            print("Already recorded:", target)
            return
        fail("ID already used. Add a revision with a new ID.")
    if "recorded_utc" in event:
        fail("recorded_utc is assigned automatically.")
    event["recorded_utc"] = datetime.now(timezone.utc).isoformat()
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as handle:
        temp = Path(handle.name)
    try:
        temp.write_text(json.dumps(event, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        # Publish only a complete file and never replace another writer's event.
        if os.name == "nt":
            temp.rename(target)
        else:
            os.link(temp, target)
    finally:
        temp.unlink(missing_ok=True)
    print("Recorded:", target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["add", "show"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("source", nargs="?", type=Path)
    args = parser.parse_args()
    if (args.action == "add") != (args.source is not None):
        parser.error("Provide a source JSON file only for add.")
    try:
        if args.action == "add":
            append_event(args.folder, json.loads(args.source.read_text(encoding="utf-8-sig")))
        else:
            events = sorted(read_events(args.folder).values(), key=lambda e: e["recorded_utc"])
            print(json.dumps(events, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

# ai-village-exploration
Exploration of AI Village traces to find something interesting, potentially unsafe model behavior

## Download and read a transcript

Request access to the [AI Village dataset](https://huggingface.co/datasets/aidigestorg/ai-village)
and set `HF_API_KEY` in the repo's gitignored `.env` file. From the repo root, try the
small Game Jam Village transcript.

```bash
uv sync
transcript=$(uv run python scripts/download.py --village game-jam-village)
uv run python scripts/read_transcript.py "$transcript" --date 2026-08-04 --type AGENT_TALK --limit 5
```

The reader prints one event per line as JSON. Omit `--village game-jam-village` to
download the Main Village transcript, which is about 550 MB. The reader loads one
day at a time. The downloader saves files under `data/raw/<commit SHA>/`. Pass
`--revision <commit SHA>` to fetch the same snapshot again.

Use `--tables small` to fetch the agent, village, goal, and chat-room metadata
along with the schema. Use `--file main-village/chat_messages.jsonl.gz` to fetch
a specific file. You can repeat `--file` in one command.

In Python or a notebook, pass the downloaded path to `iter_events` for the event
records or `iter_days` for the original day records.

```python
from itertools import islice

from aiv.transcripts import iter_events

transcript_path = "data/raw/<commit SHA>/game-jam-village/village-transcript.json"
events = iter_events(transcript_path, date="2026-08-04", event_type="AGENT_TALK")
for event in islice(events, 5):
    print(event["timestamp"], event["speakerName"], event["content"])
```

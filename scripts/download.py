"""Download selected files from the AI Village Hugging Face dataset."""

import argparse
import os
import sys
from pathlib import Path, PurePosixPath

from dotenv import load_dotenv
from huggingface_hub import HfApi, hf_hub_download
from huggingface_hub.utils import HfHubHTTPError

REPO_ID = "aidigestorg/ai-village"
VILLAGES = (
    "main-village",
    "game-jam-village",
    "open-chat-village",
    "saboteur-rpg-village",
    "swarm-village",
)
SMALL_TABLES = (
    "agents.jsonl.gz",
    "villages.jsonl.gz",
    "village_goals.jsonl.gz",
    "agent_goals.jsonl.gz",
    "chat_rooms.jsonl.gz",
)


def repo_path(value: str) -> str:
    path = PurePosixPath(value)
    if not path.parts or path.is_absolute() or ".." in path.parts or "\\" in value:
        raise argparse.ArgumentTypeError("expected a file path relative to the dataset root")
    return path.as_posix()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--village", choices=VILLAGES, default="main-village")
    parser.add_argument("--revision", default="main", help="Hub branch, tag, or commit SHA")
    parser.add_argument("--output-dir", type=Path, default=Path("data/raw"))
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument(
        "--tables",
        choices=("transcript", "small"),
        default="transcript",
        help="village transcript (default) or five metadata tables and SCHEMA.md",
    )
    selection.add_argument(
        "--file", action="append", type=repo_path, help="exact Hub file path (repeatable)"
    )
    args = parser.parse_args()

    if args.file:
        filenames = args.file
    elif args.tables == "small":
        filenames = ["SCHEMA.md", *(f"{args.village}/{table}" for table in SMALL_TABLES)]
    else:
        filenames = [f"{args.village}/village-transcript.json"]

    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    token = os.getenv("HF_API_KEY") or None
    try:
        info = HfApi().dataset_info(
            REPO_ID, revision=args.revision, token=token, expand=["sha"]
        )
        if not info.sha:
            parser.exit(1, f"Hugging Face did not return a commit for {args.revision}.\n")
        destination = args.output_dir / info.sha
        print(f"Dataset revision {info.sha}", file=sys.stderr)
        for filename in filenames:
            path = hf_hub_download(
                REPO_ID,
                filename,
                repo_type="dataset",
                revision=info.sha,
                local_dir=destination,
                token=token,
            )
            print(path)
    except HfHubHTTPError as error:
        status = error.response.status_code
        if status in (401, 403):
            parser.exit(
                1, f"Hugging Face returned HTTP {status}. Check dataset access and HF_API_KEY.\n"
            )
        parser.exit(1, f"{error}\n")
    except OSError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()

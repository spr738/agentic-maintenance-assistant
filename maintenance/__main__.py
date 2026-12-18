import argparse
import json
from dataclasses import asdict
from pathlib import Path
from .workflow import plan, review


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--asset", default="Motor 01")
    parser.add_argument("--observation", action="append")
    parser.add_argument("--decision", choices=["approved", "rejected"])
    parser.add_argument("--note", default="")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    proposal = plan(args.asset, args.observation or ["Elevated vibration near bearing"])
    result = review(proposal, args.decision, args.note) if args.decision else asdict(proposal)
    output = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(output + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()

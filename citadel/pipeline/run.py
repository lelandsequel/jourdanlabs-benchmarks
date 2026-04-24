#!/usr/bin/env python3
"""
CITADEL pipeline runner.

Requires COSMIC_API_KEY environment variable.
Request access: leland@jourdanlabs.com

Usage:
    COSMIC_API_KEY=your_key python pipeline/run.py --corpus corpus/corpus_v1.jsonl
"""

import argparse
import os
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Run CITADEL COSMIC pipeline")
    parser.add_argument("--corpus", default="corpus/corpus_v1.jsonl")
    parser.add_argument("--output", default="pipeline/outputs/predictions.jsonl")
    args = parser.parse_args()

    api_key = os.environ.get("COSMIC_API_KEY")
    if not api_key:
        print("ERROR: COSMIC_API_KEY environment variable not set.")
        print("Request an evaluation API key: leland@jourdanlabs.com")
        sys.exit(1)

    try:
        from cosmic import CitadelPipeline  # type: ignore[import]
    except ImportError:
        print("ERROR: `cosmic` package not installed.")
        print("The COSMIC engine suite is proprietary.")
        print("Request an evaluation API key: leland@jourdanlabs.com")
        sys.exit(1)

    print(f"Running CITADEL pipeline on: {args.corpus}")
    pipeline = CitadelPipeline(api_key=api_key)
    predictions = pipeline.run(corpus_path=args.corpus)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    pipeline.write_predictions(predictions, args.output)
    print(f"Predictions written to: {args.output}")
    print("Run scoring: python scoring/score.py --predictions", args.output)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Verify corpus SHA-256 seal.

Usage:
    python scoring/verify_corpus.py [--corpus PATH] [--sha PATH]
"""

import argparse
import hashlib
import sys
from pathlib import Path

EXPECTED_SHA = "a6a98dbb30794fb98413129c3a9855af2214f840b1a1fe74e5175485dab99d81"


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description="Verify CITADEL corpus SHA-256")
    parser.add_argument("--corpus", default="corpus/corpus_v1.jsonl", help="Path to corpus file")
    parser.add_argument("--sha", default=None, help="Path to .sha256 file (optional)")
    args = parser.parse_args()

    corpus_path = args.corpus
    if not Path(corpus_path).exists():
        print(f"ERROR: Corpus file not found: {corpus_path}")
        sys.exit(1)

    expected = EXPECTED_SHA
    if args.sha:
        expected = Path(args.sha).read_text().strip().split()[0]

    print(f"Computing SHA-256 for: {corpus_path}")
    actual = sha256_file(corpus_path)
    print(f"Expected: {expected}")
    print(f"Actual:   {actual}")

    if actual == expected:
        print("\n✓ Corpus integrity verified. You have the unmodified sealed corpus.")
        sys.exit(0)
    else:
        print("\n✗ SHA MISMATCH. Do not use this corpus for scoring.")
        print("  Download the original from: https://github.com/jourdanlabs/benchmarks/releases")
        sys.exit(1)


if __name__ == "__main__":
    main()
